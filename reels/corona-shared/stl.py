import json,subprocess
s=[float(x) for x in subprocess.run(['node','-e',"""const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>console.error('ERR',e.message));await p.goto('file://'+process.cwd()+'/film.html');console.log(await p.evaluate(()=>[...ST,D].join(' ')));await b.close()})()"""],capture_output=True,text=True).stdout.split()]
ts=[]
for a,b in zip(s,s[1:]):ts+= [a+(b-a)*.3,b-.12]
ts[-1]=s[-1]-.5
subprocess.run(['node','r.js','test',','.join(f'{t:.2f}' for t in ts)])
n=len(ts);r=-(-n//8)
subprocess.run(['ffmpeg','-v','error','-y','-i','t/%02d.jpg','-vf',f'scale=300:-1,tile=8x{r}','-frames:v','1','sheet.jpg'])
