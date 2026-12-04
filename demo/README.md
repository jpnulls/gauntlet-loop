# Gauntlet Loop — workflow walkthrough

A 40-second introduction to **Gauntlet Loop by Jeferson Propheta**.
The film uses warm paper, charcoal, sage, large type, and measured motion.
Every instruction is visible on screen. The original score is optional for
understanding the film.

This is a constructed workflow walkthrough, not a recording of an agent run.
The 9/10 figures are the review target. The two-round, 15-minute limit is an
example budget. Neither is presented as an observed result.

## Watch

[Play the 40-second demo in the usage guide](https://jpnulls.github.io/gauntlet-loop/#demo).

- [MP4](../docs/assets/gauntlet-loop-demo.mp4) — 1920 × 1080, 24 fps, H.264/AAC, web faststart.
- [Cover](../docs/assets/demo-cover.png) and [poster](../docs/assets/demo-poster.jpg) — actual final-film frame, 1280 × 720.
- [SRT](../docs/assets/demo-en.srt) and [WebVTT](../docs/assets/demo-en.vtt) — English captions.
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

Obtain the official Lemo-Opuscar kit separately. This project used commit
`439b98af08b04400f8fd8a8dd19cd773c0c96532`:

```sh
git clone https://github.com/lemomo-ai/lemo-opuscar.git ../lemo-opuscar
git -C ../lemo-opuscar checkout 439b98af08b04400f8fd8a8dd19cd773c0c96532
LEMO_OPUSCAR_HOME="$(cd ../lemo-opuscar && pwd)" sh build.sh
```

The build renders the picture, synthesizes the original music and interface
sounds, runs Lemo's mastering/mux script with no grain, and validates the final
MP4. It creates the captions, cover, and a contact sheet as well.

No API key, model download, network call, system installation, or browser
session is needed during the build. Dependency installation and the separate
Lemo checkout need ordinary package/Git network access.

## Edit

| File | Purpose |
| --- | --- |
| `TREATMENT.md` | Direction, six shots, pacing, and sound plan |
| `film.js` | Original deterministic Canvas scenes |
| `timeline.js` | Shared duration, chapters, cuts, cues, and captions |
| `render.cjs` | Offline Skia Canvas renderer and reading checks |
| `mix.py` | Original procedural score and sound effects |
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

Style frames, a transition strip, and final encoded contact sheets were
visually reviewed. Automated checks cover full decoding, frame count, black
intervals, web faststart, loudness, true peak, and text holds. Continuous
audiovisual playback was not independently observed in the production
environment; the validation file records that limit.

Read [CREDITS.md](CREDITS.md) for source facts, licenses, and attribution.

