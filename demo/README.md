# JP Proofcraft — workflow walkthrough

A 40-second introduction to **JP Proofcraft by Jeferson Propheta**.
The film uses warm paper, charcoal, sage, large type, and measured motion.
Every instruction is visible on screen. The original cinematic score combines
sampled strings and low brass with a deep electronic pulse, concert percussion,
and a controlled build. Sound is optional
for understanding the film.

This is a constructed workflow walkthrough, not a recording of an agent run.
The 9/10 figures are the default review target, not achieved scores. Until pass
is the default; round and time limits are optional. Independent critics depend
on host support; otherwise the skill discloses four separate review passes.

## Watch

[Play the 40-second demo in the usage guide](https://jpnulls.github.io/gauntlet-loop/#demo).

- [MP4](../docs/assets/jp-proofcraft-demo.mp4) — 1920 × 1080, 24 fps, H.264/AAC, web faststart.
- [Cover](../docs/assets/jp-proofcraft-demo-cover.png) and [poster](../docs/assets/jp-proofcraft-demo-poster.jpg) — actual final-film frame, 1280 × 720.
- [SRT](../docs/assets/jp-proofcraft-demo-en.srt) and [WebVTT](../docs/assets/jp-proofcraft-demo-en.vtt) — English captions.
- [Validation record](../docs/assets/demo-validation.json) — measured encoding, audio, and reading checks.

Project: [github.com/jpnulls/gauntlet-loop](https://github.com/jpnulls/gauntlet-loop)

The published assets live in `docs/assets/`. A local rebuild writes its outputs
into this source directory; it does not replace the published files automatically.

## Rebuild

Use Node.js 20 or newer, Python 3.11 or newer, and FFmpeg/FFprobe 7 or newer.
The production environment used Node 24.22.3, Python 3.12.16, and FFmpeg 7.1.5.

Install the small project dependencies in your preferred local environment:

```sh
npm install
python -m pip install -r requirements.txt
```

Run the current picture-and-caption rebuild from this directory:

```sh
sh build.sh
```

The build renders the picture with native Skia Canvas, copies the published
cinematic AAC track without re-encoding it, and validates the resulting MP4.
It creates captions from `timeline.js`, a cover, a poster, and contact sheets.
It needs no browser, sample download, Lemo checkout, or API key. The checked-in
`../docs/assets/jp-proofcraft-demo.mp4` supplies the approved soundtrack.

To use another local copy containing that exact approved AAC stream:

```sh
DEMO_AUDIO_SOURCE=/absolute/path/to/source.mp4 sh build.sh
```

Validation checks the AAC stream hash, rather than the source film's container
hash, so the newly branded film can itself supply the same soundtrack.
The public web audio remains 192 kb/s AAC, 48 kHz stereo.

The original production followed Lemo-Opuscar commit
`439b98af08b04400f8fd8a8dd19cd773c0c96532`. Its separately obtained
`core/render/mux.sh` was used for the earlier score mastering. The branding
rebuild preserves that finished track and uses FFmpeg stream-copy muxing.

`mix.py` remains available for deliberately rebuilding the original score.
That separate operation downloads 13 pinned CC0 orchestral recordings from
the official VSCO 2 Community Edition repository on its first run, totaling
9,480,490 bytes. It verifies each SHA-256 and caches the samples under
`out/samples/`. It is not part of the default branding rebuild.

## Edit

| File | Purpose |
| --- | --- |
| `TREATMENT.md` | Direction, six shots, pacing, and sound plan |
| `film.js` | Original deterministic Canvas scenes |
| `timeline.js` | Shared duration, chapters, cuts, cues, and captions |
| `render.cjs` | Offline Skia Canvas renderer and reading checks |
| `mix.py` | Original cinematic score, sample loading, and mix checks |
| `quality.py` | Encoded-file verification, cover, and contact sheet |

For a quick iteration:

```sh
node render.cjs --stills
node render.cjs --readcheck
node render.cjs --preview
```

The preview renders the first 10 seconds at 960 × 540. To inspect a specific
moment, run `node render.cjs --stills 17 28.2 36`.

The original scene code also supports a local browser preview through
`index.html?play`, when served by a local static server. The delivered film was
rendered offline with `@napi-rs/canvas`; it did not use a browser.

## Production notes

The requested Lemo-Opuscar workflow and Swiss Motion Graphics style informed
the treatment and production process. This film does not copy the upstream
demo. Its story, compositions, source code, music, and ending are original.
The upstream renderer could not start because the available Chromium wrapper
had no browser binary, and the official local browser download was blocked.
An original native Canvas adapter rendered the same time-driven scene code.

The reading check evaluates every frame and records the longest uninterrupted
complete view of each text object. Its threshold is 15 non-space English
characters per second plus 1.5 seconds. This is a layout/timing heuristic,
not a viewer-comprehension measurement.

For the current branding revision, all six source frames, the encoded
20-frame contact sheet, and the final encoded frame and derived cover were
visually reviewed. Automated checks cover full decoding, frame count, black
intervals, web faststart, loudness, true peak, and text holds. The separate
[post-publication browser check](../docs/assets/demo-browser-check.json)
recorded playback reaching the end of the 40-second film without a media error.
No independent listening assessment was performed. The offline production
validation retains its original inspection scope.

The historical [soundtrack revision record](../docs/assets/demo-audio-revision.json)
describes the earlier music update. The current [branding revision record](../docs/assets/demo-brand-revision.json)
records the new picture, current captions, and preservation of that published audio stream.
The repository address retains `gauntlet-loop` for compatibility; the product
name and skill selector are JP Proofcraft and `jp-proofcraft`.

Read [CREDITS.md](CREDITS.md) for source facts, licenses, and attribution.

