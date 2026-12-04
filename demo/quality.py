"""Validate the encoded film and extract actual delivery frames. No network."""
from pathlib import Path
import hashlib
import json
import re
import struct
import subprocess
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent
FILM = ROOT / 'gauntlet-loop-demo.mp4'
OUT = ROOT / 'out'
OUT.mkdir(exist_ok=True)

def run(args):
    return subprocess.run(args, check=True, capture_output=True, text=True)

probe = json.loads(run(['ffprobe', '-v', 'error', '-show_format', '-show_streams', '-of', 'json', str(FILM)]).stdout)
video = next(s for s in probe['streams'] if s['codec_type'] == 'video')
audio = next(s for s in probe['streams'] if s['codec_type'] == 'audio')
assert (video['width'], video['height']) == (1920, 1080)
assert video['r_frame_rate'] == '24/1'
assert int(video['nb_frames']) == 960
assert video['pix_fmt'] == 'yuv420p'
assert abs(float(probe['format']['duration']) - 40) < .05
assert int(audio['sample_rate']) == 48000 and audio['channels'] == 2

decode = run(['ffmpeg', '-v', 'error', '-i', str(FILM), '-map', '0:v:0', '-map', '0:a:0', '-f', 'null', '-'])
assert not decode.stderr.strip(), decode.stderr
black = run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(FILM), '-vf', 'blackdetect=d=0.02:pix_th=0.10:pic_th=0.98', '-an', '-f', 'null', '-'])
assert 'black_start:' not in black.stderr
loud = run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(FILM), '-vn', '-af', 'ebur128=peak=true', '-f', 'null', '-'])
integrated = float(re.findall(r'^\s+I:\s+(-?[\d.]+) LUFS', loud.stderr, re.M)[-1])
peak = float(re.findall(r'^\s+Peak:\s+(-?[\d.]+) dBFS', loud.stderr, re.M)[-1])
assert -15 <= integrated <= -13, integrated
assert peak <= -1, peak

atoms = []
with FILM.open('rb') as f:
    while True:
        offset = f.tell()
        head = f.read(8)
        if len(head) < 8:
            break
        size, kind = struct.unpack('>I4s', head)
        if size == 1:
            size = struct.unpack('>Q', f.read(8))[0]
        if size == 0:
            size = FILM.stat().st_size - offset
        atoms.append((kind.decode('ascii', errors='replace'), offset))
        f.seek(offset + size)
positions = dict(atoms)
assert positions['moov'] < positions['mdat'], 'MP4 faststart is missing.'

reading = json.loads((OUT/'reading-check.json').read_text())
assert reading['rows'] and all(x['pass'] for x in reading['rows'])

frames = OUT / 'review-frames'
frames.mkdir(exist_ok=True)
run(['ffmpeg', '-y', '-v', 'error', '-i', str(FILM), '-vf', 'fps=1/2,scale=480:270', str(frames/'frame_%02d.png')])
files = sorted(frames.glob('frame_*.png'))
assert len(files) == 20
sheet = Image.new('RGB', (1280, 1000), '#e6e9e2')
draw = ImageDraw.Draw(sheet)
for i, file in enumerate(files):
    im = Image.open(file).convert('RGB').resize((320,180), Image.Resampling.LANCZOS)
    x, y = i % 4 * 320, i // 4 * 200
    sheet.paste(im, (x,y))
    draw.text((x+10, y+183), f'~{i*2:02d}s', fill='#252624')
sheet.save(OUT/'contact-sheet.png')

run(['ffmpeg', '-y', '-v', 'error', '-ss', '36', '-i', str(FILM), '-frames:v', '1', str(OUT/'cover-source.png')])
cover = Image.open(OUT/'cover-source.png').convert('RGB').resize((1280,720), Image.Resampling.LANCZOS)
cover.save(ROOT/'cover.png', optimize=True)
cover.save(ROOT/'poster.jpg', quality=91, optimize=True)
assert (ROOT/'cover.png').stat().st_size < 1_000_000

srt = (ROOT/'subtitles_en.srt').read_text()
vtt = 'WEBVTT\n\n' + re.sub(r'(\d{2}:\d{2}:\d{2}),(\d{3})', r'\1.\2', srt)
(ROOT/'subtitles_en.vtt').write_text(vtt)

result = {
    'film': FILM.name,
    'duration_seconds': float(probe['format']['duration']),
    'resolution': [1920,1080], 'fps': 24, 'frames': int(video['nb_frames']),
    'video_codec': video['codec_name'], 'pixel_format': video['pix_fmt'],
    'color_space': video.get('color_space'), 'color_range': video.get('color_range'),
    'audio_codec': audio['codec_name'], 'sample_rate': int(audio['sample_rate']), 'channels': audio['channels'],
    'integrated_lufs': integrated, 'true_peak_dbfs': peak,
    'full_decode_errors': 0, 'detected_black_intervals': 0,
    'faststart': True,
    'reading_holds_passed': len(reading['rows']),
    'reading_rule': reading['rule'],
    'film_bytes': FILM.stat().st_size,
    'cover_bytes': (ROOT/'cover.png').stat().st_size,
    'sha256': hashlib.sha256(FILM.read_bytes()).hexdigest(),
    'review_limit': 'Frame sheets and transitions were visually reviewed; continuous audiovisual playback was not independently observed in this environment.'
}
(ROOT/'validation.json').write_text(json.dumps(result, indent=2)+'\n')
print(json.dumps(result, indent=2))

