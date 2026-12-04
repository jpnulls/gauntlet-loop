// Original film timing. Seconds are shared by the picture and procedural score.
window.FILM = {
  duration: 40,
  fps: 24,
  bpm: 120,
  cuts: [0, 7, 14, 21, 28, 33],
  chapters: ['01 / The goal', '02 / The budget', '03 / The critics', '04 / The repair', '05 / The result', 'Try Gauntlet Loop'],
  cues: [0, .5, 1, 7, 7.5, 8.5, 9, 14, 14.5, 15, 15.5, 16, 21, 21.5, 22, 23, 24, 28, 28.5, 33, 33.5],
  silence: [[20.5, 21], [32.5, 33]],
  captions: [
    {t0:0, t1:7, text:'Use $gauntlet-loop. Goal: improve a product page so visitors understand the offer and start a trial.'},
    {t0:7, t1:14, text:'Choose a run length. This example uses two rounds and a 15-minute limit for the entire run.'},
    {t0:14, t1:21, text:'Design, Content, Language, and Visual QA each need at least 9 out of 10. This is the target, not an achieved score.'},
    {t0:21, t1:28, text:'Two rounds allow a first review, one repair, and a second review. Stop early if the first version passes.'},
    {t0:28, t1:33, text:'Receive the best reviewed version, actual scores, and remaining issues. A budget limit may end before approval.'},
    {t0:33, t1:40, text:'Install Gauntlet Loop by Jeferson Propheta. npx skills add jpnulls/gauntlet-loop --skill gauntlet-loop'}
  ]
};
