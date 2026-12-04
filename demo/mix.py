"""Original, deterministic score and interface foley. No downloaded samples."""
from pathlib import Path
import json
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt

ROOT = Path(__file__).resolve().parent
timeline = json.loads((ROOT / 'out/timeline.json').read_text())
RATE = 48000
duration = timeline['duration']
mix = np.zeros((round(duration * RATE), 2), dtype=np.float64)
rng = np.random.default_rng(71829)

def add(sound, at, gain=1., pan=0.):
    start = round(at * RATE)
    if start >= len(mix):
        return
    n = min(len(sound), len(mix) - start)
    left, right = np.sqrt((1-pan)/2), np.sqrt((1+pan)/2)
    mix[start:start+n, 0] += gain * left * sound[:n]
    mix[start:start+n, 1] += gain * right * sound[:n]

def pluck(frequency, seconds=.72):
    t = np.arange(round(seconds * RATE)) / RATE
    attack = np.minimum(1., t/.009)
    envelope = attack * np.exp(-6*t)
    return envelope * (np.sin(2*np.pi*frequency*t) + .17*np.sin(2*np.pi*2*frequency*t) + .055*np.sin(2*np.pi*3*frequency*t))

def tap():
    t = np.arange(round(.09 * RATE)) / RATE
    noise = rng.standard_normal(len(t))
    noise = sosfilt(butter(2, [1200, 6200], 'bandpass', fs=RATE, output='sos'), noise)
    return (.55*noise + .22*np.sin(2*np.pi*780*t)) * np.exp(-65*t) * np.minimum(1, t/.002)

def paper():
    t = np.arange(round(.26 * RATE)) / RATE
    noise = rng.standard_normal(len(t))
    noise = sosfilt(butter(2, [500, 4200], 'bandpass', fs=RATE, output='sos'), noise)
    return noise * np.sin(np.pi*t/.26)**2 * np.exp(-8*t)

# D major, a sparse original figure with gaps for the reading holds.
frequencies = [293.665, 369.994, 440.000, 329.628, 246.942, 369.994, 293.665, 440.000]
for beat in range(0, 66):
    at = beat * .5
    if beat % 4 not in (0, 3):
        continue
    if any(a <= at < b for a, b in timeline['silence']):
        continue
    freq = frequencies[(beat//2) % len(frequencies)]
    gain = .045 if at < 14 else .057
    if at >= 28:
        gain *= .55
    add(pluck(freq), at, gain, (-.17 if beat % 2 else .17))
    if beat % 8 == 0:
        add(pluck(146.832, 1.2), at, .025, 0)

for i, at in enumerate(timeline['cues']):
    add(paper() if i % 4 == 0 else tap(), at, .065 if i % 4 == 0 else .038, ((i % 3)-1)*.12)

# Two sound bridges: a short note anticipates the next section and carries across it.
add(pluck(440, 1.05), 6.75, .033, .13)
add(pluck(369.994, 1.05), 27.75, .03, -.13)

# Final resolving chord, low and dry, with room to decay under the install command.
for freq in (293.665, 369.994, 440):
    t = np.arange(round(5.8*RATE)) / RATE
    sound = np.sin(2*np.pi*freq*t) * np.minimum(1,t/.035) * np.exp(-1.05*t)
    add(sound, 33.5, .024, 0)

for a, b in timeline['silence']:
    start, end = round(a*RATE), round(b*RATE)
    fade = round(.03*RATE)
    mix[start:start+fade] *= np.linspace(1,0,fade)[:,None]
    mix[start+fade:end] = 0

mix[-round(.3*RATE):] *= np.linspace(1,0,round(.3*RATE))[:,None]
peak = float(np.max(np.abs(mix)))
if peak > .8:
    mix *= .8/peak
wavfile.write(ROOT/'out/mix.wav', RATE, np.round(mix*32767).astype(np.int16))
print(f'Original score: {duration}s, {RATE}Hz stereo, peak {20*np.log10(max(peak,1e-9)):.1f} dBFS before mastering.')

def stamp(seconds):
    ms = round(seconds*1000)
    return f'{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}'

captions = '\n\n'.join(f'{i+1}\n{stamp(x["t0"])} --> {stamp(x["t1"])}\n{x["text"]}' for i,x in enumerate(timeline['captions']))
(ROOT/'subtitles_en.srt').write_text(captions+'\n')
