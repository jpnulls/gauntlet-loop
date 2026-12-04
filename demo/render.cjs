// Original offline Canvas adapter for this film. No browser or network access.
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const { spawn } = require('node:child_process');
const { once } = require('node:events');
let canvasModule;
try { canvasModule = require('@napi-rs/canvas'); }
catch {
  const runtime = process.env.CODEX_PRIMARY_RUNTIME_NODE_MODULES;
  if (!runtime) throw new Error('Install the project dependencies with npm install.');
  canvasModule = require(path.join(runtime, '@napi-rs/canvas'));
}
const { createCanvas, GlobalFonts } = canvasModule;
const root = __dirname;
const output = path.join(root, 'out');
fs.mkdirSync(output, {recursive:true});
GlobalFonts.registerFromPath(path.join(root, 'fonts/Inter.ttf'), 'Inter');
const canvas = createCanvas(1920,1080);
const scope = {console, URLSearchParams, innerWidth:1920, innerHeight:1080, location:{search:''},
  document:{getElementById:()=>canvas,fonts:{load:()=>Promise.resolve()}}};
scope.window=scope;
vm.createContext(scope);
for(const file of ['timeline.js','film.js']) vm.runInContext(fs.readFileSync(path.join(root,file),'utf8'),scope,{filename:file});

async function main(){
  await new Promise(resolve=>setImmediate(resolve));
  if(!scope.READY) throw new Error('Film did not initialize.');
  const mode=process.argv[2]||'--stills';
  if(mode==='--stills'){
    const times=process.argv.slice(3).map(Number);
    const picks=times.length?times:[2,10,17,25,30,36];
    const folder=path.join(root,'stills');fs.mkdirSync(folder,{recursive:true});
    for(const t of picks){
      if(!Number.isFinite(t)||t<0||t>scope.DUR)throw new Error('Invalid still time.');
      scope.render(t);
      const target=path.join(folder,`t_${t.toFixed(2)}.png`);
      fs.writeFileSync(target,canvas.toBuffer('image/png'));console.log(target);
    }
    return;
  }
  if(mode==='--readcheck'){
    const frames=new Map(),seen=new Map(),step=1/scope.FILM.fps;
    for(let f=0;f<scope.DUR*scope.FILM.fps;f++){
      const t=f*step;scope.render(t);
      for(const b of scope.TEXTS(t)){
        const key=b.id+'\0'+b.text;
        seen.set(key,{id:b.id,text:b.text});
        if(![b.x0,b.y0,b.x1,b.y1].every(Number.isFinite)||b.x1-b.x0<=0||b.y1-b.y0<=0)continue;
        if(b.x0<0||b.y0<0||b.x1>1920||b.y1>1080)continue;
        if(!frames.has(key))frames.set(key,{id:b.id,text:b.text,first:t,last:t,run:step,best:step});
        else {
          const item=frames.get(key);
          item.run=t-item.last<step*1.5?item.run+step:step;
          item.last=t;item.best=Math.max(item.best,item.run);
        }
      }
    }
    const rows=[...seen.entries()].map(([key,item])=>{
      const hold=frames.get(key)?.best||0;
      const needed=Math.max(1.5,[...item.text].filter(x=>! /\s/.test(x)).length/15+1.5);
      return {id:item.id,text:item.text,required_seconds:+needed.toFixed(3),visible_seconds:+hold.toFixed(3),pass:hold+.001>=needed};
    });
    fs.writeFileSync(path.join(output,'reading-check.json'),JSON.stringify({rule:'15 non-space English characters per second plus 1.5 seconds; longest uninterrupted complete view',rows},null,2)+'\n');
    for(const row of rows)console.log(`${row.pass?'PASS':'FAIL'} ${row.id}: ${row.visible_seconds}s / ${row.required_seconds}s`);
    if(rows.some(row=>!row.pass))process.exitCode=1;
    return;
  }
  if(mode==='--video'||mode==='--preview'){
    const preview=mode==='--preview';
    const target=path.join(output,preview?'preview.mp4':'video.mp4');
    const vf=preview?'scale=960:540:out_range=tv:out_color_matrix=bt709':'scale=out_range=tv:out_color_matrix=bt709';
    const encode=['-vf',vf,'-preset',preview?'fast':'medium'];
    const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','24','-c:v','mjpeg','-i','pipe:0',
      '-c:v','libx264',...encode,'-crf','18','-pix_fmt','yuv420p','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',target],{stdio:['pipe','inherit','inherit']});
    const finished=new Promise((resolve,reject)=>{ff.on('error',reject);ff.on('close',code=>code===0?resolve():reject(new Error(`ffmpeg exited ${code}`)));});
    ff.stdin.on('error',()=>{});
    const total=(preview?10:scope.DUR)*scope.FILM.fps,start=Date.now();
    try{
      for(let f=0;f<total;f++){
        scope.render(f/scope.FILM.fps);
        const buffer=canvas.toBuffer('image/jpeg',95);
        if(!ff.stdin.write(buffer))await Promise.race([once(ff.stdin,'drain'),finished]);
        if(f%120===0)console.log(`Rendered ${f}/${total} frames in ${((Date.now()-start)/1000).toFixed(1)}s`);
      }
      ff.stdin.end();await finished;console.log(target);
    }catch(error){ff.kill();throw error;}
    return;
  }
  throw new Error('Use --stills [seconds...], --readcheck, --preview, or --video.');
}
main().catch(error=>{console.error(error);process.exitCode=1;});
