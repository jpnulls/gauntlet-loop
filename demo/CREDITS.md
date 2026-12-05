# Credits and source facts

**JP Proofcraft by Jeferson Propheta (@jpnulls).**

Original film, musical composition, arrangement, source code, treatment, and
captions created for this project. The cinematic score uses the CC0 orchestral
instrument recordings credited below, plus original synthesized layers. No
film soundtrack recording, stock footage, recorded voice, or generated imagery
appears in the film.

## Source facts shown

Checked against the project files on 2026-12-05:

| Film content | Source |
| --- | --- |
| Author and exact installation command | [Project README](https://github.com/jpnulls/gauntlet-loop/blob/main/README.md) |
| Product-page goal and optional run limits | [Interactive guide](https://jpnulls.github.io/gauntlet-loop/) |
| Design, Content, Language, and Verification (Visual QA for visual work) | [Skill](https://github.com/jpnulls/gauntlet-loop/blob/main/skills/jp-proofcraft/SKILL.md) |
| Each critic must reach at least 9/10; required checks also pass | [Skill](https://github.com/jpnulls/gauntlet-loop/blob/main/skills/jp-proofcraft/SKILL.md) |
| Until pass by default; round and time limits are optional | [Guide](https://jpnulls.github.io/gauntlet-loop/) |
| A limit may stop before approval; report remaining issues honestly | [Skill](https://github.com/jpnulls/gauntlet-loop/blob/main/skills/jp-proofcraft/SKILL.md) |

The film shows no fabricated critic results, execution timeline, performance
improvement, install count, user count, star count, or third-party endorsement.

## Production method and dependencies

- [VSCO 2 Community Edition](https://versilian-studios.com/vsco-community/),
  Versilian Studios, [CC0 1.0](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/LICENSE).
  Recordings by Sam Gossner and Simon Dalzell; sample cutting by Elan Hickler.
  The score uses 13 pinned cello, violin, horn, trombone, and concert-percussion
  recordings from commit `440300901dfe9275fd84e0b7763af1f8443ae62e`.
  `mix.py` records the source paths and SHA-256 values and verifies each download.
  The composition and processing are original; no film theme or OST is used.

- [Lemo-Opuscar](https://github.com/lemomo-ai/lemo-opuscar), by lemomo-ai,
  commit `439b98af08b04400f8fd8a8dd19cd773c0c96532`. The Swiss Motion Graphics
  style and production workflow informed this film. The original production invoked the
  separately obtained MIT-licensed `core/render/mux.sh`; the current branding build
  copies the resulting AAC track through FFmpeg without re-encoding it. Its Markdown/style
  documents use CC BY-NC 4.0 with the upstream film-creation permissions; none
  of those upstream documents is redistributed in this project.
- [Inter](https://github.com/google/fonts/tree/main/ofl/inter), by the Inter
  Project Authors, SIL Open Font License 1.1. The font and its full license are
  included in `fonts/`. No font modifications were made.
- [@napi-rs/canvas](https://github.com/Brooooooklyn/canvas), version 0.1.100,
  MIT. Used as the native Skia Canvas renderer. Installed separately.
- [FFmpeg](https://ffmpeg.org/) performs encoding, mastering, extraction, and
  validation. [NumPy](https://numpy.org/), [SciPy](https://scipy.org/), and
  [Pillow](https://python-pillow.org/) support the original audio and QA tools.
  Dependencies are obtained separately under their respective licenses.

No upstream author or company endorsement is implied.

## Reuse

Original HTML, JavaScript, Python, shell code, and JSON are MIT-licensed; see
`LICENSE`. The original film, cover, captions, and documentation are licensed
under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Suggested credit: **“JP Proofcraft by Jeferson Propheta (@jpnulls)”**, with a
link to [the project](https://github.com/jpnulls/gauntlet-loop).
Preserve the font license and upstream dependency notices when redistributing
those components. These permissions do not relicense Lemo's separate style
library.

