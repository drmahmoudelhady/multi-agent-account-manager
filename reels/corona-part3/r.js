const {chromium}=require('playwright');const {spawn}=require('child_process');const fs=require('fs');
(async()=>{const mode=process.argv[2],b=await chromium.launch();
const mk=async()=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.stack));await p.goto('file://'+__dirname+'/film.html');await p.evaluate(()=>Promise.all([...document.fonts].map(f=>f.load())));return p};
const shot=(p,t,o)=>p.evaluate(([t,o])=>{render(t,o);return cv.toDataURL('image/jpeg',.94)},[t,o]).then(s=>Buffer.from(s.slice(23),'base64'));
if(mode=='test'){const ts=process.argv[3].split(',').map(Number),ps=await Promise.all([0,1,2,3].map(mk));console.log(await ps[0].evaluate(()=>ST.map(x=>+x.toFixed(2)).join(' ')));fs.rmSync('t',{recursive:true,force:true});fs.mkdirSync('t');await Promise.all(ps.map(async(p,k)=>{for(let i=k;i<ts.length;i+=4)fs.writeFileSync(`t/${String(i).padStart(2,'0')}.jpg`,await shot(p,ts[i]))}))}
else{const n=4,ps=await Promise.all([...Array(n)].map(mk)),D=await ps[0].evaluate(()=>D),F=Math.round(D*30);
await Promise.all(ps.map(async(p,k)=>{const a=Math.floor(F*k/n),z=Math.floor(F*(k+1)/n);const f=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','17','-pix_fmt','yuv420p',`seg${k}.mp4`],{stdio:['pipe',1,2]});for(let i=a;i<z;i++){const s=await shot(p,i/30);if(!f.stdin.write(s))await new Promise(r=>f.stdin.once('drain',r))}f.stdin.end();await new Promise(r=>f.on('close',r))}))}
await b.close()})()
