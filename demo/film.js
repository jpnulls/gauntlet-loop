// Original Canvas 2D film. Every frame is a pure function of time.
(() => {
  const canvas = document.getElementById('film');
  const c = canvas.getContext('2d');
  const W = 1920, H = 1080;
  const P = { paper:'#f7f7f4', white:'#ffffff', ink:'#252624', muted:'#61655e', line:'#d9ddd3', green:'#365b39', soft:'#e9eee4' };
  let boxes = [], prefix = '', clock = 0;
  const clamp = x => Math.max(0, Math.min(1, x));
  function ease(x) {
    x=clamp(x); let a=0,b=1;
    for(let i=0;i<14;i++){const t=(a+b)/2, u=1-t, q=3*u*u*t*.7+3*u*t*t*.2+t*t*t; if(q<x)a=t;else b=t;}
    const t=(a+b)/2; return 3*(1-t)*t*t+t*t*t;
  }
  const p = (t, start, duration=.5) => ease((t-start)/duration);
  function rect(x,y,w,h,color=P.white) { c.fillStyle=color;c.fillRect(x,y,w,h); }
  function rule(x,y,w,color=P.line,h=1) { rect(x,y,w,h,color); }
  function path(points,color=P.ink,width=2) {
    c.beginPath();points.forEach(([x,y],i)=>i?c.lineTo(x,y):c.moveTo(x,y));c.strokeStyle=color;c.lineWidth=width;c.stroke();
  }
  function box(text,id,x,y,w,h,full=true) {
    const m=c.getTransform();
    const points=[[x,y],[x+w,y],[x,y+h],[x+w,y+h]].map(([a,b])=>[m.a*a+m.c*b+m.e,m.b*a+m.d*b+m.f]);
    boxes.push({id:prefix+id,text,x0:Math.min(...points.map(v=>v[0])),y0:Math.min(...points.map(v=>v[1])),x1:full?Math.max(...points.map(v=>v[0])):innerWidth+1,y1:Math.max(...points.map(v=>v[1]))});
  }
  function text(id,words,x,y,size=40,weight=500,color=P.ink,show=1,leading=1.2) {
    if(show<=.001)return;
    // Integer hundreds render consistently in both browser Canvas and native Skia.
    c.save();c.font=`${Math.round(weight/100)*100} ${size}px Inter`;c.textBaseline='top';c.fillStyle=color;
    c.letterSpacing=size>=90?`${-size*.025}px`:'0px';
    const lines=words.split('\n'),height=size*leading*lines.length;
    const width=Math.max(...lines.map(line=>c.measureText(line).width));
    c.beginPath();c.rect(x-4,y-2,width+10,height+5);c.clip();
    lines.forEach((line,i)=>c.fillText(line,x,y+i*size*leading+(1-show)*size*1.25));
    box(words,id,x,y,width,height,show>.999);
    c.restore();
  }
  function arrow(x,y,w,color=P.ink) { path([[x,y],[x+w,y]],color,3);path([[x+w-12,y-10],[x+w,y],[x+w-12,y+10]],color,3); }
  function outlined(x,y,w,h) { rect(x,y,w,h); c.strokeStyle=P.line;c.lineWidth=1.5;c.strokeRect(x,y,w,h); }
  function loopMark(x,y) {
    c.save();c.translate(x,y);c.beginPath();c.arc(0,0,15,.45,Math.PI*1.92);c.strokeStyle=P.ink;c.lineWidth=3;c.stroke();
    path([[13,-15],[15,-4],[4,-6]],P.ink,3);c.restore();
  }
  function chrome(scene,t) {
    prefix='global-';loopMark(112,62);
    text('brand','Gauntlet Loop',146,43,31,600);
    text('disclosure','Workflow walkthrough',1454,47,22,450,P.muted);
    rule(96,973,1728);
    prefix=`footer-${scene}-`;
    text('chapter',FILM.chapters[scene],96,1004,22,450,P.muted);
    prefix='global-';text('english','English throughout',1582,1004,20,450,P.muted);
    // The chapter cursor is neutral; the green signal stays in the main composition.
    rule(96,973,1728*clamp(t/FILM.duration),P.ink,2);
  }
  function goal(t) {
    text('label','Your project, with a clear brief.',96,185,25,500,P.muted);
    text('title','Start with\na goal.',96,263,124,600,P.ink,1,1.05);
    text('note','Say what the work should accomplish.',96,630,28,400,P.muted,p(t,.5));
    text('invoke','Use $gauntlet-loop.',96,751,40,500,P.ink,p(t,1));
    outlined(1008,240,816,541);
    rect(1008,240,7,541*p(t,0),P.green);
    text('cardlabel','Goal',1056,286,23,500,P.muted,p(t,0));
    text('example','Improve this product page\nso visitors understand the offer\nand start a trial.',1056,365,37,500,P.ink,p(t,.25),1.5);
    rule(1056,628,720);
    text('source','Example from the usage guide',1056,670,23,400,P.muted,p(t,.5));
    text('defaults','AAA craft. Natural English.',1008,829,29,450,P.muted,p(t,1));
  }
  function budget(t) {
    text('label','Keep the quality bar. Choose the effort.',96,185,25,500,P.muted);
    text('title','Set\na limit.',96,263,124,600,P.ink,p(t,7),1.05);
    text('rounddef','One round = one reviewed version.',96,630,28,400,P.muted,p(t,7.5));
    const x=864,y=260,w=960;
    rect(x,y,w,96,'#eaece5');
    ['Until pass','1 round','2 rounds'].forEach((s,i)=>text('mode'+i,s,x+34+i*320,y+29,28,500,P.ink,p(t,7)));
    const sel=p(t,8,.5);rule(x+7+sel*640,y+89,306,P.green,7);
    text('timeLabel','Time limit for the entire run',x,y+164,27,450,P.muted,p(t,7.5));
    text('minutes','15 min',x+678,y+133,64,550,P.ink,p(t,7.5));
    outlined(x,510,w,231);
    text('promptLabel','Prompt',x+32,542,22,500,P.muted,p(t,8));
    text('prompt','Budget: At most 2 rounds;\nat most 15 minutes for the entire run.',x+32,594,31,450,P.ink,p(t,8.5),1.55);
    text('alternative','Until pass is the default.',x,810,28,450,P.muted,p(t,9));
  }
  function critics(t) {
    text('label','Independent views of the same version.',96,185,25,500,P.muted);
    text('number','04',82,251,300,500,P.ink,p(t,14),1.0);
    text('title','Focused critics.',96,580,68,550,P.ink,p(t,14.5));
    text('target','At least 9/10 from each.',96,728,37,500,P.ink,p(t,15));
    text('targetNote','The target, not a recorded score.',96,790,23,400,P.muted,p(t,15));
    const names=['Design','Content','Language','Visual QA'];
    const desc=['Direction and craft','Accuracy and usefulness','Clear, natural English','Layout and usability'];
    const x=864,y=273;
    names.forEach((name,i)=>{
      const at=14+i*.25, q=p(t,at);
      rule(x,y+i*124+104,960);
      text('critic'+i,name,x+28,y+i*124,36,550,P.ink,q);
      text('desc'+i,desc[i],x+350,y+i*124+5,27,400,P.muted,q);
    });
    rect(x,268,6,481*p(t,14,2),P.green);
    text('checks','Required checks must also pass.',x,817,28,450,P.muted,p(t,16));
  }
  function repair(t) {
    text('label','What two rounds permit',96,185,25,500,P.muted);
    text('title','Review. Repair.\nReview again.',96,259,108,600,P.ink,p(t,21),1.1);
    const xs=[96,696,1296], y=650, labels=['First review','One repair','Second review'];
    labels.forEach((s,i)=>{
      outlined(xs[i],y,528,148);
      text('step'+i,s,xs[i]+30,y+48,36,500,P.ink,p(t,21+i*.25));
    });
    arrow(640,724,39);arrow(1240,724,39);
    // One signal line connects the coordinated operation, then holds.
    rule(96,837,1728*p(t,21.5,2.5),P.green,7);
    text('stop','Stop early if the first version passes.',96,881,27,450,P.muted,p(t,23));
    text('single','One coordinated repair.',1296,350,29,450,P.muted,p(t,22));
  }
  function result(t) {
    text('label','A useful result, even at the limit.',96,185,25,500,P.muted);
    text('title','The best\nreviewed version.',96,268,100,600,P.ink,p(t,28),1.1);
    const x=1056,y=265;
    rect(x-48,y,6,454*p(t,28,.5),P.green);
    ['The artifact','Actual scores','Remaining issues'].forEach((s,i)=>{
      text('item'+i,s,x,y+i*141,46,500,P.ink,p(t,28+i*.125));rule(x,y+i*141+93,768);
    });
    text('limit','A limit can end the run before approval.',96,730,31,450,P.muted,p(t,28.5));
    text('proof','No missing evidence becomes a pass.',96,807,27,450,P.muted,p(t,28.5));
  }
  function install(t) {
    text('label','A skill by Jeferson Propheta',96,185,25,500,P.muted);
    text('title','Gauntlet Loop.',96,273,125,600,P.ink,p(t,33));
    text('command','npx skills add jpnulls/gauntlet-loop --skill gauntlet-loop',96,496,46,450,P.ink,p(t,33));
    rule(96,587,1728*p(t,33,.5),P.green,7);
    text('repo','github.com/jpnulls/gauntlet-loop',96,654,35,500,P.ink,p(t,33.5));
    text('guide','Guide: jpnulls.github.io/gauntlet-loop',96,737,29,400,P.muted,p(t,33.5));
    text('action','Bring a goal. Choose your run.',96,851,30,450,P.muted,p(t,34));
  }
  const scenes=[goal,budget,critics,repair,result,install];
  function scene(index,t,tx=0,ty=0) {
    const since=t-FILM.cuts[index];
    let scale=1;
    if(index===0)scale=1+.012*p(t,0,1);
    if(index===2||index===5)scale=1+.025*(1-p(since,.5,.5));
    c.save();c.translate(tx,ty);c.translate(960,500);c.scale(scale,scale);c.translate(-960,-500);
    prefix=`s${index}-`;scenes[index](t);c.restore();
  }
  window.DUR=FILM.duration;
  window.EV=FILM.cues.map((t,i)=>({t,type:i%4===0?'paper':'snap',gain:.65}));
  window.render = t => {
    clock=Math.min(39.999,Math.max(0,t));
    const vw=innerWidth,vh=innerHeight;
    if(canvas.width!==vw||canvas.height!==vh){canvas.width=vw;canvas.height=vh;}
    c.setTransform(vw/W,0,0,vh/H,0,0);rect(0,0,W,H,P.paper);boxes=[];
    let index=0;FILM.cuts.forEach((start,i)=>{if(clock>=start)index=i;});
    const since=clock-FILM.cuts[index];
    if(index>0&&since<.5){
      const q=p(since,0,.5);
      c.save();c.beginPath();c.rect(0,145,W,795);c.clip();
      if(index===4){scene(index-1,FILM.cuts[index]-.01,0,-795*q);scene(index,clock,0,795*(1-q));}
      else{scene(index-1,FILM.cuts[index]-.01,-W*q,0);scene(index,clock,W*(1-q),0);}
      c.restore();
    } else {
      // Small, motivated reframing: push for the goal, pull back for review and final action.
      scene(index,clock);
    }
    chrome(index,clock);
  };
  window.TEXTS = () => boxes;
  Promise.all([400,450,500,550,600].map(w=>document.fonts.load(`${w} 80px Inter`))).then(()=>{
    window.READY=true;
    const query=new URLSearchParams(location.search);
    window.render(Number(query.get('t'))||0);
    if(query.has('play')){
      let start=null;
      const frame=now=>{start??=now;window.render(((now-start)/1000)%FILM.duration);requestAnimationFrame(frame);};
      requestAnimationFrame(frame);
    }
  });
})();
