import json,subprocess,numpy as np,wave,re,sys
sys.path.insert(0,'.');import cfg
SR=44100;TEMPO=cfg.TEMPO;LEAD=.12
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'au/{cfg.TAKE}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
a=json.load(open(f'au/{cfg.TAKE}.json'))
h=441;e=np.array([np.sqrt(np.mean(x[i:i+h]**2)) for i in range(0,len(x)-h,h)]);q=e<e.max()*.018
P=[[]];w='';prev=''
for c,s,t in zip(a['characters'],a['character_start_times_seconds'],a['character_end_times_seconds']):
    if c.isspace():
        if w:P[-1].append([w,ws,we]);w=''
        if c=='\n' and prev=='\n':P.append([])
    else:
        if not w:ws=s
        w+=c;we=t
    prev=c
if w:P[-1].append([w,ws,we])
pe=[p[-1][2] for p in P];cuts=[];i=0
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]:j+=1
        s,t=i*.01,j*.01
        cap=.32 if any(s-.3<z<t+.3 for z in pe) else .16
        if any(s-.35<P[k][-1][2]<t+.35 for k in cfg.LONG):cap=.6
        if s<.02:cap=.0
        if t-s>cap+.04:m=s+cap*.6;cuts.append((m,m+(t-s-cap)))
        i=j
    else:i+=1
out=[];p=0
for s,t in cuts:out.append(x[int(p*SR):int(s*SR)].copy());p=t
out.append(x[int(p*SR):].copy())
for k in out:
    n=min(220,len(k)//2);r=np.linspace(0,1,n)
    if n:k[:n]*=r;k[-n:]*=r[::-1]
y=np.concatenate(out)
W=wave.open('vo_t.wav','wb');W.setnchannels(1);W.setsampwidth(2);W.setframerate(SR);W.writeframes((y*32767).clip(-32767,32767).astype('<i2').tobytes());W.close()
subprocess.run(['ffmpeg','-v','error','-y','-i','vo_t.wav','-af',f'atempo={TEMPO},highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120','vo.wav'])
mp=lambda t:(t-sum(min(max(t-s,0),z-s) for s,z in cuts))/TEMPO+LEAD
DP=[p.split() for p in re.search(r'T="""(.*?)"""',open('gen.py',encoding='utf8').read(),re.S).group(1).split('\n\n')]
assert [len(p) for p in P]==[len(p) for p in DP]==[sum(c) for c in cfg.CUT],([len(p) for p in P],[len(p) for p in DP],[sum(c) for c in cfg.CUT])
P=[[[cfg.OV.get((i,j),d),round(mp(s),3),round(mp(t),3)] for j,(d,(_,s,t)) in enumerate(zip(a,b))] for i,(a,b) in enumerate(zip(DP,P))]
json.dump(P,open('words.json','w'),ensure_ascii=False)
for i,p in enumerate(P):print(i,' '.join(f'{w}@{s:.2f}' for w,s,t in p),'end',p[-1][2])
