import json,subprocess,numpy as np,wave
SR=44100;TEMPO=1.11;LEAD=.12
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','au/eg_drama_v4_1.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
h=441;e=np.array([np.sqrt(np.mean(x[i:i+h]**2)) for i in range(0,len(x)-h,h)]);q=e<e.max()*.018
a=json.load(open('au/eg_drama_v4_1.json'));P=[[]];w='';prev=''
for c,s,t in zip(a['characters'],a['character_start_times_seconds'],a['character_end_times_seconds']):
    if c.isspace():
        if w:P[-1].append([w,ws,we]);w=''
        if c=='\n' and prev=='\n':P.append([])
    else:
        if not w:ws=s
        w+=c;we=t
    prev=c
P[-1].append([w,ws,we])
pe=[p[-1][2] for p in P]
cuts=[];i=0
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]:j+=1
        s,t=i*.01,j*.01
        cap=.34 if any(s-.3<z<t+.3 for z in pe) else .17
        if any(s-.35<P[k][-1][2]<t+.35 for k in(8,9)):cap=.6
        if s<.02:cap=.0
        if t-s>cap+.04:m=s+cap*.6;cuts.append((m,m+(t-s-cap)))
        i=j
    else:i+=1
out=[];p=0
for s,t in cuts:out.append(x[int(p*SR):int(s*SR)].copy());p=t
out.append(x[int(p*SR):].copy())
for k in out:
    n=min(220,len(k)//2);r=np.linspace(0,1,n);k[:n]*=r;k[-n:]*=r[::-1] if n else 1
y=np.concatenate(out)
W=wave.open('vo_t.wav','wb');W.setnchannels(1);W.setsampwidth(2);W.setframerate(SR);W.writeframes((y*32767).astype('<i2').tobytes());W.close()
subprocess.run(['ffmpeg','-v','error','-y','-i','vo_t.wav','-af',f'atempo={TEMPO},highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120','vo.wav'])
def mp(t):return (t-sum(min(max(t-s,0),z-s) for s,z in cuts))/TEMPO+LEAD
P=[[[w,round(mp(s),3),round(mp(t),3)] for w,s,t in p] for p in P]
import re
DT=re.search(r'T=\"\"\"(.*?)\"\"\"',open('gen.py',encoding='utf8').read(),re.S).group(1)
DP=[x.split() for x in DT.split('\n\n')]
assert [len(p) for p in P]==[len(p) for p in DP],([len(p) for p in P],[len(p) for p in DP])
P=[[[d,*w[1:]] for d,w in zip(a,b)] for a,b in zip(DP,P)]
json.dump(P,open('words.json','w'),ensure_ascii=False)
for i,p in enumerate(P):print(i,' '.join(f'{w}@{s:.2f}' for w,s,t in p),'end',p[-1][2])
