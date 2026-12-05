// Original film timing. Seconds are shared by the picture and procedural score.
window.FILM = {
  duration: 40,
  fps: 24,
  bpm: 120,
  cuts: [0, 7, 14, 21, 28, 33],
  chapters: ['01 / The goal', '02 / Until pass', '03 / The critics', '04 / The repair', '05 / The result', 'Try JP Proofcraft'],
  cues: [0, .5, 1, 7, 7.5, 8.5, 9, 14, 14.5, 15, 15.5, 16, 21, 21.5, 22, 23, 24, 28, 28.5, 33, 33.5],
  silence: [[20.5, 21], [32.5, 33]],
  captions: [
    {t0:0, t1:7, text:'Use JP Proofcraft. This fictional product-page brief illustrates the workflow; it is not a recorded run.'},
    {t0:7, t1:14, text:'Until pass is the default. Continue until all critics and required checks pass. Round, time, or cost caps are optional.'},
    {t0:14, t1:21, text:'Design, Content, Language, and Verification: 9 out of 10 each by default, not achieved scores. Visual QA applies to visual work.'},
    {t0:21, t1:28, text:'Review, repair, and review again while useful progress is possible. Stop after a valid pass.'},
    {t0:28, t1:33, text:'Report the artifact, status, scores, and gaps. Missing evidence is not a pass.'},
    {t0:33, t1:40, text:'JP Proofcraft by Jeferson Propheta. Install: npx skills add jpnulls/gauntlet-loop --skill jp-proofcraft'}
  ]
};
