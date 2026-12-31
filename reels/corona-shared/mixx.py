import numpy as np,subprocess,json,sys
from scipy.ndimage import uniform_filter1d as uf
sys.path.insert(0,'.')
sr=44100;P=json.load(open('words.json'));LE=P[-1][-1][2]+.08;D=round(LE+1.5,1);n=int(sr*D);t=np.arange(n)/sr;w=lambda p,i:P[p][i][1]
def dec(f):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float);return x/abs(x).max()
fx=np.zeros(n)
def add(o,s,x,v,fade=.02):
    if s<0:x=x[int(-s*sr):];s=0
    i=int(s*sr);m=min(len(x),n-i)
    if m<=0:return
    x=x[:m].copy();f=min(int(fade*sr),m);x[-f:]*=np.linspace(1,0,f);o[i:i+m]+=x*v
L=lambda p:dec('../sfxlib/generados/'+p+'.wav')
LIB={'pop':L('pop/pop'),'boom':L('impact/boom'),'w0':L('whoosh/w2'),'w1':L('whoosh/w3'),'w2':L('whoosh/w1'),'br':dec('../cov/au/braam.mp3'),'shim':dec('../cov2/au/shimmer.mp3'),'stamp':dec('../cov3/au/stamp.mp3'),'zap':dec('../cov3/au/zap.mp3'),'clock':dec('../cov3/au/clock.mp3'),'pages':dec('../cov3/au/pages.mp3')}
on=lambda x:np.argmax(abs(x)>.25)/sr
pk=lambda x:np.argmax(abs(x))/sr
import ev
for k in ev.OWN:LIB[k]=dec(f'au/{k}.mp3')
for k,q in enumerate(ev.CUTS):x=LIB[f'w{k%3}'];add(fx,w(*q)-pk(x),x,.25)
for name,q,off,v,fade in ev.E:
    x=LIB[name];s=(LE if q=='LE' else w(*q))+off
    add(fx,s-(on(x) if name in('br','boom','pop','stamp') or name in ev.HIT else 0),x,v,fade)
mu=dec('au/music.mp3')[:n];mu=np.pad(mu,(0,n-len(mu)));vo=np.zeros(n);add(vo,.12,dec('vo.wav'),.9)
env=uf(abs(vo),int(.18*sr));g=uf(1-.6*np.clip(env/.03,0,1),int(.15*sr));au=np.ones(n)
for q,a,b,v in ev.HOLE:
    s=w(*q);au*=1-(1-v)*np.clip((t-s-a)/.08,0,1)*np.clip((s+b-t)/.03,0,1)
bed=mu*.24*g*au+fx*.62*(.3+.7*g);o=(vo+bed)*np.clip(t/.01,0,1)*np.clip((D-t)/.35,0,1)
r=lambda x:20*np.log10(np.sqrt(np.mean(x[env>.03]**2)));print('voice over bed dB',round(r(vo)-r(bed),1),'D',D)
o*=.9/abs(o).max();o.astype('<f4').tofile('a.f32')
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','1','-i','a.f32','-af','loudnorm=I=-14:TP=-1.5:LRA=9','-ar','48000','-ac','2','a.wav'])
subprocess.run(['ffmpeg','-v','error','-y','-i','a.wav','-b:a','128k','a.mp3'])
