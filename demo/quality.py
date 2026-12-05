"""Validate the encoded film and extract actual delivery frames. No network."""
from pathlib import Path
import hashlib
import json
import os
import re
import struct
import subprocess
import textwrap
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent
FILM = ROOT / 'jp-proofcraft-demo.mp4'
OUT = ROOT / 'out'
OUT.mkdir(exist_ok=True)
SOURCE = Path(os.environ.get('DEMO_AUDIO_SOURCE', ROOT.parent / 'docs/assets/jp-proofcraft-demo.mp4')).resolve()
APPROVED_ORIGINAL_SHA256 = '8f651b24ef52556627243684d30674a9dc4981f8fd122836438b3ee44ac626d4'
APPROVED_AUDIO_SHA256 = 'd5181671ed5765298d9656cf4bad3c77a84af6c8bc138ab36cdc1d06934b3f62'
COVER = ROOT / 'jp-proofcraft-demo-cover.png'
POSTER = ROOT / 'jp-proofcraft-demo-poster.jpg'

def run(args):
    return subprocess.run(args, check=True, capture_output=True, text=True)

def audio_hash(file):
    # ADTS stores the copied AAC packets outside either MP4 container. Equal
    # hashes prove the encoded score was preserved without another generation.
    result = subprocess.run(
        ['ffmpeg', '-v', 'error', '-i', str(file), '-map', '0:a:0', '-c', 'copy', '-f', 'adts', '-'],
        check=True, capture_output=True).stdout
    return hashlib.sha256(result).hexdigest()

source_audio_hash = audio_hash(SOURCE)
delivered_audio_hash = audio_hash(FILM)
assert source_audio_hash == APPROVED_AUDIO_SHA256, 'The soundtrack differs from the approved public score.'
assert source_audio_hash == delivered_audio_hash, 'The encoded audio stream changed.'

probe = json.loads(run(['ffprobe', '-v', 'error', '-show_format', '-show_streams', '-of', 'json', str(FILM)]).stdout)
video = next(s for s in probe['streams'] if s['codec_type'] == 'video')
audio = next(s for s in probe['streams'] if s['codec_type'] == 'audio')
assert (video['width'], video['height']) == (1920, 1080)
assert video['r_frame_rate'] == '24/1'
assert int(video['nb_frames']) == 960
assert video['pix_fmt'] == 'yuv420p'
assert video['color_space'] == 'bt709' and video['color_range'] == 'tv'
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
cover.save(COVER, optimize=True)
cover.save(POSTER, quality=91, optimize=True)
assert COVER.stat().st_size < 1_000_000

timeline = json.loads((OUT/'timeline.json').read_text())

def stamp(seconds):
    milliseconds = round(seconds * 1000)
    hours, milliseconds = divmod(milliseconds, 3_600_000)
    minutes, milliseconds = divmod(milliseconds, 60_000)
    seconds, milliseconds = divmod(milliseconds, 1000)
    return f'{hours:02}:{minutes:02}:{seconds:02},{milliseconds:03}'

end = 0
for item in timeline['captions']:
    assert end <= item['t0'] < item['t1'] <= timeline['duration']
    end = item['t1']
srt = '\n\n'.join(
    f"{i+1}\n{stamp(item['t0'])} --> {stamp(item['t1'])}\n" + '\n'.join(textwrap.wrap(item['text'], width=72))
    for i, item in enumerate(timeline['captions'])) + '\n'
(ROOT/'jp-proofcraft-demo-en.srt').write_text(srt)
vtt = 'WEBVTT\n\n' + re.sub(r'(\d{2}:\d{2}:\d{2}),(\d{3})', r'\1.\2', srt)
(ROOT/'jp-proofcraft-demo-en.vtt').write_text(vtt)

result = {
    'revision': 'jp-proofcraft-rebrand-2.0.1',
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
    'cover_bytes': COVER.stat().st_size,
    'sha256': hashlib.sha256(FILM.read_bytes()).hexdigest(),
    'audio_preservation': {
        'approved_original_git_blob_sha1': 'f936e683672138ebb1c355eb9a1d361a1733c86f',
        'approved_original_film_sha256': APPROVED_ORIGINAL_SHA256,
        'input_film': os.path.relpath(SOURCE, ROOT),
        'input_film_sha256': hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
        'method': 'FFmpeg stream copy; SHA-256 of extracted ADTS AAC streams',
        'source_audio_sha256': source_audio_hash,
        'delivered_audio_sha256': delivered_audio_hash,
        'encoded_audio_unchanged': True,
        'music_regenerated': False
    },
    'source_sha256': {name: hashlib.sha256((ROOT/name).read_bytes()).hexdigest()
                      for name in ['film.js', 'timeline.js', 'render.cjs', 'build.sh', 'quality.py']},
    'rebuild_command': 'sh build.sh',
    'captions': {'count': len(timeline['captions']), 'source': 'timeline.js', 'validated_timing': True},
    'review_limit': 'Automated encoding, timing, and audio-preservation checks. Continuous audiovisual playback and an independent listening assessment were not performed.',
    'visual_review': {'status': 'pending', 'contact_sheet': 'out/contact-sheet.png', 'final_frame': 'out/cover-source.png'}
}
(ROOT/'jp-proofcraft-demo-validation.json').write_text(json.dumps(result, indent=2)+'\n')
print(json.dumps(result, indent=2))

