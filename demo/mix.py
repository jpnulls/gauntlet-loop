"""Original dark cinematic cue, with a small pinned CC0 orchestral sample set.

Instrument recordings: VSCO 2 Community Edition, Versilian Studios (CC0 1.0).
Composition, arrangement, electronic layers, and processing are original.
No film recording, melody, or upstream example composition is used.
The first build fetches only the 13 verified WAVs below (9,480,490 bytes).
"""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from functools import lru_cache
import hashlib
import json
import urllib.parse
import urllib.request
import warnings
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, resample_poly, fftconvolve

SAMPLE_MANIFEST = {'source': 'https://github.com/sgossner/VSCO-2-CE',
 'commit': '440300901dfe9275fd84e0b7763af1f8443ae62e',
 'license': 'CC0-1.0',
 'samples': [{'id': 'cello_low_1',
              'path': 'Strings/Cello Section/spic/spic_E1_v2_RR1.wav',
              'root_midi': 40,
              'bytes': 459140,
              'git_blob_sha1': '9d40bd22e27a51218e404019a2b5920529cb2015',
              'sha256': 'c7fec3551d21e326c2478ce9073cf8239485de835042c01e34c85fd692bf1ff4'},
             {'id': 'cello_low_2',
              'path': 'Strings/Cello Section/spic/spic_E1_v2_RR2.wav',
              'root_midi': 40,
              'bytes': 494612,
              'git_blob_sha1': 'aa826bae797c1c9b5a4191859fd65321c93949c0',
              'sha256': '3ef89c9e64a719046cc77dd06af6cda941d0dace8556e24d6bf3ae12fc00a735'},
             {'id': 'cello_mid_1',
              'path': 'Strings/Cello Section/spic/spic_F2_v2_RR1.wav',
              'root_midi': 53,
              'bytes': 339830,
              'git_blob_sha1': '3c0258c27207d83e8f932c732c74534b077e3c08',
              'sha256': '840ea94753ece4334d62da823cd74a83c3fc8ff28166ff8a71f589d75fc6e591'},
             {'id': 'cello_mid_2',
              'path': 'Strings/Cello Section/spic/spic_F2_v2_RR2.wav',
              'root_midi': 53,
              'bytes': 399308,
              'git_blob_sha1': 'a383e1f075923e4452286f07b4c1a2aae7b9a0b7',
              'sha256': 'f00536e596eadd7b61f944f812e7d08683ee0d7ddfedac6573516657585dfbbe'},
             {'id': 'violin_1',
              'path': 'Strings/Violin Section/Spic/VlnEns_Spic_F#3_v2_rr1.wav',
              'root_midi': 66,
              'bytes': 166870,
              'git_blob_sha1': 'f08c57a675190d1f562d4055b8fda58064f69cdc',
              'sha256': 'b24b5f833660b73c9ea8beade5faa73989a7016916cf5f1bece93bdb4938b221'},
             {'id': 'violin_2',
              'path': 'Strings/Violin Section/Spic/VlnEns_Spic_F#3_v2_rr2.wav',
              'root_midi': 66,
              'bytes': 192442,
              'git_blob_sha1': '2e51e90cf6031974c73c1045a7c97f1e6587140b',
              'sha256': 'c310364866ff7e0c15a442bf23ba2d4b2bc874682d35a44817d1b00d19e215a7'},
             {'id': 'horn',
              'path': 'Brass/F Horn/sus/MOHorn_sus_F2_v3_1.wav',
              'root_midi': 53,
              'bytes': 1692688,
              'git_blob_sha1': 'af9345753c5b31083a3e344dd7bbf6c978de59c3',
              'sha256': '87351ffabbfb953553edb38d0f53c5f2a3f95a9085024461346ea977afb296bc'},
             {'id': 'trombone',
              'path': 'Brass/Tenor Trombone/sus/tenortbn_sus_F1_v3_1.wav',
              'root_midi': 41,
              'bytes': 1197948,
              'git_blob_sha1': '81a07a374fad649fb6d2589cea8756b0af3fc8f2',
              'sha256': '7993b96b4a0643f413332cd1321ce992c31a883343a992511d343b9b6ff979b6'},
             {'id': 'tremolo',
              'path': 'Strings/Violin Section/Trem/VlnEns_Trem_F#3_v1.wav',
              'root_midi': 66,
              'bytes': 1829444,
              'git_blob_sha1': '1384eeefa5ddd8423f47f492cdef76d3b0197e48',
              'sha256': 'd6e58dc498d520ca1a8e2a487c83722bf80c59f11e3d919daf01485ba7cbe644'},
             {'id': 'drum_1',
              'path': 'Percussion/BDrumNewhit_v5_rr1_Sum.wav',
              'root_midi': None,
              'bytes': 588092,
              'git_blob_sha1': '6a3b5a0fdc56be45b6188c026b2221c31ba8ecb4',
              'sha256': '642aaf3375eaff1307973f7de3ccbf74d18e71fb3cf9412e021b08fc3bf1981c'},
             {'id': 'drum_2',
              'path': 'Percussion/BDrumNewhit_v5_rr2_Sum.wav',
              'root_midi': None,
              'bytes': 614388,
              'git_blob_sha1': 'cb6a7fc6201c4466ab5ea2a0bc62359a04d2ca37',
              'sha256': 'a83943f8125ae39469ef5dab1d0be2fe3145c6842c0621b27be5d86aa44b325d'},
             {'id': 'snare',
              'path': 'Percussion/Snare2-HitNS_v5_rr1_Sum.wav',
              'root_midi': None,
              'bytes': 252338,
              'git_blob_sha1': 'a0168bb64d2c075717920758ea52269a5df44de4',
              'sha256': 'b9849b49d0c440ff5aa189d80b89e0f865410b2c67f808d62293c2a1a9b19369'},
             {'id': 'cymbal',
              'path': 'Percussion/cymbal-crash1_mp_rr1.wav',
              'root_midi': None,
              'bytes': 1253390,
              'git_blob_sha1': '41338062a3c8c9510959464334b38bbdcdfd1677',
              'sha256': '36d5beaaaa28cd4865a71647f89743ba4e7f5f76a3a3bc011548ead7303050fc'}]}

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'out'
CACHE = OUT / 'samples'
CACHE.mkdir(parents=True, exist_ok=True)
timeline = json.loads((OUT / 'timeline.json').read_text())
RATE = 48000
DURATION = float(timeline['duration'])
COUNT = round(DURATION * RATE)
rng = np.random.default_rng(917403)
STEMS = {name: np.zeros((COUNT, 2), dtype=np.float64)
         for name in ('strings', 'brass', 'pulse', 'percussion', 'space')}
SPECS = {item['id']: item for item in SAMPLE_MANIFEST['samples']}


def fetch_sample(spec):
    path = CACHE / (spec['id'] + '.wav')
    if path.exists():
        data = path.read_bytes()
    else:
        url = ('https://raw.githubusercontent.com/sgossner/VSCO-2-CE/'
               + SAMPLE_MANIFEST['commit'] + '/'
               + urllib.parse.quote(spec['path'], safe='/'))
        with urllib.request.urlopen(url, timeout=30) as response:
            data = response.read(spec['bytes'] + 1)
    if len(data) != spec['bytes'] or hashlib.sha256(data).hexdigest() != spec['sha256']:
        raise ValueError('Sample checksum failed: ' + spec['id'])
    if not path.exists():
        path.write_bytes(data)
    return path


with ThreadPoolExecutor(max_workers=4) as pool:
    list(pool.map(fetch_sample, SPECS.values()))


def hz(note):
    return 440 * 2 ** ((note - 69) / 12)


def filt(sound, cutoff, kind='lowpass', order=2):
    return sosfilt(butter(order, cutoff, kind, fs=RATE, output='sos'), sound, axis=0)


def fade(seconds, attack=.008, release=.12):
    length = round(seconds * RATE)
    result = np.ones(length)
    a, r = min(round(attack * RATE), length), min(round(release * RATE), length)
    if a:
        result[:a] *= np.sin(np.linspace(0, np.pi / 2, a)) ** 2
    if r:
        result[-r:] *= np.cos(np.linspace(0, np.pi / 2, r)) ** 2
    return result


def add(stem, sound, at, gain=1, pan=0):
    start = round(at * RATE)
    if start < 0:
        sound, start = sound[-start:], 0
    if start >= COUNT:
        return
    length = min(len(sound), COUNT - start)
    if sound.ndim == 1:
        sound = sound[:length, None] * np.array([
            np.sqrt((1 - pan) / 2), np.sqrt((1 + pan) / 2)])
    STEMS[stem][start:start + length] += sound[:length] * gain


SOURCES = {}
ROOT_MEASUREMENTS = {}
for name, spec in SPECS.items():
    with warnings.catch_warnings():
        warnings.simplefilter('ignore', wavfile.WavFileWarning)
        rate, sound = wavfile.read(CACHE / (name + '.wav'))
    if np.issubdtype(sound.dtype, np.integer):
        sound = sound.astype(np.float64) / (2 ** (sound.dtype.itemsize * 8 - 1))
    else:
        sound = sound.astype(np.float64)
    if sound.ndim == 2:
        sound = np.mean(sound, axis=1)
    sound -= np.mean(sound)
    peak = float(np.max(np.abs(sound)))
    onset = max(0, int(np.flatnonzero(np.abs(sound) > peak * .02)[0]) - round(.004 * rate))
    sound = sound[onset:]
    measured_root = spec['root_midi']
    if measured_root is not None:
        expected = hz(measured_root)
        estimates = []
        for begin in (.08, .13, .20, .28, .38):
            part = sound[round(begin * rate):round((begin + .19) * rate)]
            if len(part) < round(.12 * rate):
                continue
            part = sosfilt(butter(2, [expected * .7, expected * 3.1],
                                 fs=rate, btype='bandpass', output='sos'), part)
            correlation = fftconvolve(part, part[::-1], mode='full')[len(part) - 1:]
            lower, upper = int(rate / (expected * 1.10)), int(rate / (expected * .90))
            lag = lower + int(np.argmax(correlation[lower:upper]))
            denominator = correlation[lag - 1] - 2 * correlation[lag] + correlation[lag + 1]
            shift = (.5 * (correlation[lag - 1] - correlation[lag + 1]) / denominator
                     if abs(denominator) > 1e-20 else 0)
            estimates.append(69 + 12 * np.log2((rate / (lag + shift)) / 440))
        measured_root = float(np.median(estimates))
        ROOT_MEASUREMENTS[name] = {
            'nominal_midi': spec['root_midi'],
            'measured_midi': measured_root,
            'correction_cents': round((spec['root_midi'] - measured_root) * 100, 3),
        }
    sound = sound / max(float(np.max(np.abs(sound))), 1e-12) * .80
    SOURCES[name] = rate, sound, measured_root


def extend(sound, needed):
    if len(sound) >= needed:
        return sound[:needed].copy()
    loop = sound[round(.6 * RATE):min(len(sound) - round(.3 * RATE), round(2.8 * RATE))]
    if len(loop) < round(.1 * RATE):
        return np.pad(sound, (0, needed - len(sound)))
    cross = min(round(.085 * RATE), len(loop) // 5)
    while len(sound) < needed:
        blend = np.linspace(0, 1, cross)
        sound = np.concatenate((sound[:-cross], sound[-cross:] * (1 - blend)
                                + loop[:cross] * blend, loop[cross:]))
    return sound[:needed]


@lru_cache(maxsize=320)
def note(name, pitch, seconds, attack=.008, release=.10):
    rate, source, root = SOURCES[name]
    pitch_ratio = 2 ** ((pitch - root) / 12) if root is not None else 1.0
    ratio = Fraction(RATE / (rate * pitch_ratio)).limit_denominator(2048)
    sound = resample_poly(source, ratio.numerator, ratio.denominator)
    sound = extend(sound, round(seconds * RATE))
    return sound * fade(seconds, attack, release)


def chord(at):
    # Original harmonic arc: a minor pedal opens into suspended tension and resolves.
    if at < 7:
        return 41, (53, 56, 60), 'Fm'
    if at < 14:
        return 37, (53, 56, 63), 'Dbadd9'
    if at < 21:
        return 39, (53, 58, 63), 'Ebsus2'
    if at < 28:
        return 41, (53, 56, 60), 'Fm'
    if at < 33:
        return 39, (53, 58, 63), 'Ebsus2'
    return 41, (53, 56, 60), 'Fm'


# Low electronic pulse: weight plus audible upper harmonics for small speakers.
def pulse(pitch, seconds=.36):
    t = np.arange(round(seconds * RATE)) / RATE
    phase = 2 * np.pi * hz(pitch) * t
    wave = (np.sin(phase) + .64 * np.sin(2 * phase) + .32 * np.sin(3 * phase)
            + .16 * np.sin(4 * phase) + .065 * np.sin(6 * phase)) / 2.185
    wave = np.tanh(wave * 1.6) / np.tanh(1.6)
    return filt(wave, 650) * fade(seconds, .012, .16)


for step in range(70):
    at = step * .5
    if at >= 34:
        continue
    if at < 7 and step % 2:
        continue
    root, _, _ = chord(at)
    strength = .078 if at < 7 else .106 if at < 28 else .070
    strength *= (1, .70, .86, .64, .96, .68, .82, .60)[step % 8]
    add('pulse', pulse(root - 12), at, strength)
    if 14 <= at < 28:
        add('pulse', pulse(root, .19), at + .25, strength * .18)

# Sampled cello spiccato: restrained eighth notes, round-robin bow strokes.
for step in range(112):
    at = 7 + step * .25
    if at >= 35:
        break
    root, _, _ = chord(at)
    pattern = (0, 7, 0, 3, 7, 10, 7, 3)
    pitch = root + pattern[step % 8]
    family = 'cello_low_' if pitch < 47 else 'cello_mid_'
    name = family + str(1 + step % 2)
    length = .255 if step % 4 == 0 else .220
    velocity = (.90, .55, .67, .52, .84, .57, .68, .48)[step % 8]
    velocity *= 1 + rng.uniform(-.055, .055)
    gain = .098 if at < 14 else .120 if at < 28 else .066
    if at >= 33:
        gain *= max(0, (35 - at) / 2)
    sound = filt(note(name, pitch, length, .006, .065), 5400)
    add('strings', sound, at, gain * velocity, -.18)

# A higher string layer opens the arrangement during the build.
for step in range(56):
    at = 14 + step * .25
    if at >= 28:
        break
    root, upper, _ = chord(at)
    pattern = (0, 7, 3, 7, 0, 5, 7, 3)
    pitch = root + 24 + pattern[step % 8]
    sound = filt(note('violin_' + str(1 + step % 2), pitch, .225, .006, .065), 6500)
    gain = .054 * (.75 if at < 17 else 1.0) * (1 if step % 4 == 0 else .63)
    add('strings', sound, at + .009, gain, .27)

# Tremolo beds introduce sustained tension behind the moving strings.
for at, seconds, gain, pitch in ((0, 6.9, .021, 65), (7, 6.9, .029, 68),
                               (14, 6.5, .038, 70), (21, 6.9, .043, 65),
                               (28, 4.5, .030, 70), (33, 6.8, .034, 65)):
    sound = filt(note('tremolo', pitch, seconds, .6, .9), 5600)
    add('strings', sound, at, gain, .16)
    add('strings', sound, at + .026, gain * .30, -.25)

# Real low brass and horns supply large, slow swells instead of a synth melody.
for at, seconds, intensity in ((0, 5.6, .42), (7, 5.5, .70), (14, 6.4, .86),
                                (21, 6.8, 1.0), (28, 4.4, .60), (33, 6.9, .92)):
    root, upper, _ = chord(at)
    t = np.arange(round(seconds * RATE)) / RATE
    swell = np.interp(t, [0, .45, seconds * .40, seconds * .70, seconds],
                     [.12, .40, 1.0, .82, 0])
    low = filt(note('trombone', root, seconds, .14, .7), 3300)
    fifth = filt(note('trombone', root + 7, seconds, .20, .7), 3400)
    add('brass', low * swell, at, .145 * intensity, -.075)
    add('brass', fifth * swell, at + .023, .060 * intensity, .075)
    for voice, pitch in enumerate(upper):
        horn = filt(note('horn', pitch, seconds, .19, .7), 4200)
        add('brass', horn * swell, at + voice * .017, .052 * intensity,
            (-.20, .12, .27)[voice])

# Concert percussion, with sparse accents following the scene structure.
DRUM_EVENTS = [(0, .17), (4, .12), (7, .25), (9, .19), (10.5, .13),
               (12, .19), (14, .29), (16, .24), (18, .24), (19.5, .16),
               (21, .34), (23, .25), (24.5, .19), (26, .27), (27, .17),
               (28, .19), (33, .36)]
for index, (at, gain) in enumerate(DRUM_EVENTS):
    sound = filt(note('drum_' + str(1 + index % 2), 0, 2.65, .002, .5), 2800)
    sound = filt(sound, 37, 'highpass')
    add('percussion', sound, at, gain)
for index, at in enumerate((8.5, 10, 12.5, 15.5, 17.5, 19.5, 22.5, 24, 25.5, 27)):
    sound = filt(note('snare', 0, .64, .002, .22), 4700)
    add('percussion', sound, at, .067 if at < 21 else .085, .10)
for at, gain in ((7, .038), (14, .048), (21, .060), (33, .075)):
    sound = filt(note('cymbal', 0, 4.6, .004, 1.0), 6000)
    add('percussion', sound, at, gain, .22)

# Short reverse cymbal air anticipates each major move without film-score samples.
for at in (7, 14, 21, 33):
    source = note('cymbal', 0, 1.45, .01, .15)[::-1].copy()
    source = filt(source, [450, 4200], 'bandpass')
    source *= np.linspace(0, 1, len(source)) ** 1.8
    add('space', source, at - 1.45, .034, -.12)

# A compact dark room ties together the sampled players and electronic pulse.
room_source = STEMS['strings'] * .70 + STEMS['brass'] + STEMS['percussion'] * .35
room_source = filt(filt(room_source, 210, 'highpass'), 4600)
for delay, gain, cross in ((.071, .14, True), (.113, .12, False), (.179, .095, True),
                          (.293, .075, False), (.431, .055, True), (.683, .038, False),
                          (1.037, .021, True)):
    shift = round(delay * RATE)
    reflected = room_source[:-shift, ::-1] if cross else room_source[:-shift]
    STEMS['space'][shift:] += reflected * gain

# Preserve the exact two breaths; smooth the shoulders to avoid cut clicks.
delivery = np.ones(COUNT)
for begin, end in timeline['silence']:
    width = round(.13 * RATE)
    a, b = round(begin * RATE), round(end * RATE)
    delivery[a - width:a] *= np.cos(np.linspace(0, np.pi / 2, width)) ** 2
    delivery[a:b] = 0
    delivery[b:b + width] *= np.sin(np.linspace(0, np.pi / 2, width)) ** 2
delivery[:round(.035 * RATE)] *= np.sin(np.linspace(0, np.pi / 2, round(.035 * RATE))) ** 2
delivery[-round(1.35 * RATE):] *= np.cos(np.linspace(0, np.pi / 2, round(1.35 * RATE))) ** 2

mix = filt(sum(STEMS.values()), 30, 'highpass')
# A smooth low shelf keeps the orchestra audible above the deep pulse.
shelf_db, shelf_hz = -5.0, 120.0
amplitude = 10 ** (shelf_db / 40)
omega = 2 * np.pi * shelf_hz / RATE
cosine = np.cos(omega)
beta = 2 * np.sqrt(amplitude) * np.sin(omega) / np.sqrt(2)
b = amplitude * np.array([(amplitude + 1) - (amplitude - 1) * cosine + beta,
                          2 * ((amplitude - 1) - (amplitude + 1) * cosine),
                          (amplitude + 1) - (amplitude - 1) * cosine - beta])
a = np.array([(amplitude + 1) + (amplitude - 1) * cosine + beta,
              -2 * ((amplitude - 1) + (amplitude + 1) * cosine),
              (amplitude + 1) + (amplitude - 1) * cosine - beta])
mix = sosfilt(np.array([np.r_[b / a[0], 1.0, a[1:] / a[0]]]), mix, axis=0)
mix *= delivery[:, None]
mix *= .70 / max(float(np.max(np.abs(mix))), 1e-12)

# Linked stereo bus compression controls orchestral transients before mastering.
# One-millisecond control blocks are interpolated for smooth gain changes.
blocks = np.max(np.abs(mix).reshape(-1, 48, 2), axis=(1, 2))
detector = np.empty(len(blocks))
previous = 0.0
for index, level in enumerate(blocks):
    coefficient = np.exp(-.001 / (.0015 if level > previous else .140))
    previous = coefficient * previous + (1 - coefficient) * level
    detector[index] = previous
detector_db = 20 * np.log10(np.maximum(detector, 1e-10))
over = np.maximum(detector_db + 15, 0)
reduction_db = over * (1 - 1 / 2.5)
gain_curve = np.interp(np.arange(COUNT), np.arange(len(blocks)) * 48 + 24,
                       10 ** (-reduction_db / 20))
mix *= gain_curve[:, None]
peak_before = float(np.max(np.abs(mix)))
normalization = 10 ** (-3.1 / 20) / max(peak_before, 1e-12)
mix *= normalization
assert np.isfinite(mix).all()
frequency = np.fft.rfftfreq(COUNT, 1 / RATE)
power = np.sum(np.abs(np.fft.rfft(mix, axis=0)) ** 2, axis=1)
low = float(power[(frequency >= 20) & (frequency < 120)].sum())
rest = float(power[(frequency >= 120) & (frequency <= 20000)].sum())
low_ratio = float(10 * np.log10(max(low, 1e-20) / max(rest, 1e-20)))
metrics = {
    'revision': 'original-dark-cinematic-v3',
    'duration_seconds': DURATION, 'sample_rate': RATE, 'channels': 2,
    'format': '32-bit float WAV', 'tempo_bpm': 120,
    'direction': 'Original dark cinematic orchestral-electronic cue',
    'arrangement': 'Deep pulse, sampled spiccato cellos/violins, low brass swells, tremolo tension, concert percussion, controlled minor resolution.',
    'sample_peak_dbfs': float(20 * np.log10(np.max(np.abs(mix)))),
    'rms_dbfs': float(20 * np.log10(np.sqrt(np.mean(mix ** 2)))),
    'low_20_120_to_rest_120_20000_db': low_ratio,
    'stereo_correlation': float(np.corrcoef(mix.T)[0, 1]),
    'low_shelf_db': shelf_db,
    'low_shelf_hz': shelf_hz,
    'bus_compressor_ratio': 2.5,
    'max_bus_gain_reduction_db': float(np.max(reduction_db)),
    'breath_intervals_seconds': timeline['silence'],
    'breath_peak_absolute': [float(np.max(np.abs(mix[round(a * RATE):round(b * RATE)]))) for a, b in timeline['silence']],
    'max_adjacent_sample_delta': float(np.max(np.abs(np.diff(mix, axis=0)))),
    'sample_library': SAMPLE_MANIFEST['source'],
    'sample_commit': SAMPLE_MANIFEST['commit'],
    'sample_license': SAMPLE_MANIFEST['license'],
    'sample_count': len(SPECS), 'download_bytes': sum(s['bytes'] for s in SPECS.values()),
    'sample_checksums': 'All 13 files verified against pinned SHA-256 values.',
    'source_pitch_measurements': ROOT_MEASUREMENTS,
    'composition': 'Original notes, arrangement, electronic pulse, effects, and processing. No film recording or melody used.',
    'review_limit': 'Numerical encoding/balance checks; these metrics do not establish subjective listening quality.'
}
wavfile.write(OUT / 'mix.wav', RATE, mix.astype(np.float32))
(OUT / 'audio-mix-check.json').write_text(json.dumps(metrics, indent=2) + '\n')
(OUT / 'sample-manifest.json').write_text(json.dumps(SAMPLE_MANIFEST, indent=2) + '\n')
print(json.dumps(metrics, indent=2))


def stamp(seconds):
    ms = round(seconds * 1000)
    return f'{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}'


captions = '\n\n'.join(
    f'{i + 1}\n{stamp(item["t0"])} --> {stamp(item["t1"])}\n{item["text"]}'
    for i, item in enumerate(timeline['captions'])) + '\n'
caption_path = ROOT / 'subtitles_en.srt'
if not caption_path.exists() or caption_path.read_text() != captions:
    caption_path.write_text(captions)
