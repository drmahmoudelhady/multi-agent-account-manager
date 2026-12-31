import numpy as np,subprocess,json
from scipy.ndimage import uniform_filter1d as uf
sr=44100;P=json.load(open('words.json'));D=round(P[-1][-1][2]+.08+1.5,1);LE=P[-1][-1][2]+.08;n=int(sr*D);t=np.arange(n)/sr
P=json.load(open('words.json'));w=lambda p,i:P[p][i][1]
def dec(f,flt=None,norm=1):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f]+(['-af',flt] if flt else [])+['-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float);return x/abs(x).max() if norm else x
fx=np.zeros(n)
def add(o,s,x,v,fade=.02):
    if s<0:x=x[int(-s*sr):];s=0
    i=int(s*sr);m=min(len(x),n-i);x=x[:m].copy();f=min(int(fade*sr),m);x[-f:]*=np.linspace(1,0,f);o[i:i+m]+=x*v
A=lambda k,**q:dec(f'au/{k}.mp3',**q);L=lambda p:dec('../sfxlib/generados/'+p+'.wav')
on=lambda x:np.argmax(abs(x)>.25)/sr
door,doors,party,cnt,scan,tape,candle,city,shim,drop=[A(k) for k in('door','doors','party','counter','scan','tape','candle','city','shimmer','drop')]
B=lambda k:dec(f'../cov/au/{k}.mp3');br,ri,sh=B('braam'),B('riser'),B('ship')
W=[L('whoosh/w2'),L('whoosh/w3'),L('whoosh/w1')];pop=L('pop/pop');boom=L('impact/boom');heart=L('impact/heart')
pk=lambda x:np.argmax(abs(x))/sr
add(fx,.5-pk(door),door,.8);add(fx,w(0,2)-.1,W[0],.4);add(fx,w(0,8)-on(br),br,.7)
add(fx,w(1,0),sh,.32,1);add(fx,w(1,9)-.1,party,.4,.6)
for k,(p,i) in enumerate([(2,0),(2,3),(3,0),(3,4),(4,0),(7,0),(8,0),(10,0),(10,5)]):x=W[k%3];add(fx,w(p,i)-pk(x),x,.26)
add(fx,w(2,8),heart,.45);add(fx,w(3,3)-on(boom),boom,.6);add(fx,w(3,3),tape,.22)
add(fx,w(4,8)-on(br),br,.7);add(fx,w(4,8)+.1,tape,.25)
add(fx,w(5,0)+.15,doors,.55);add(fx,w(5,5),heart,.35)
add(fx,w(6,0),cnt,.4);add(fx,w(6,7),cnt,.45);add(fx,w(6,7)+.55-on(boom),boom,.65)
add(fx,w(7,9)-.35,scan,.4);add(fx,w(7,12)-on(br),br,.8)
add(fx,w(8,0),city,.35,.6);add(fx,w(9,10)-.1,candle,.5)
add(fx,w(10,5),shim,.3,.5);add(fx,w(10,12)-pk(drop),drop,.7);add(fx,LE-on(br),br,.5,1.0)
mu=dec('au/music.mp3')[:n];mu=np.pad(mu,(0,n-len(mu)))
vo=np.zeros(n);add(vo,.12,dec('vo.wav'),.9)
env=uf(abs(vo),int(.18*sr));g=uf(1-.6*np.clip(env/.03,0,1),int(.15*sr))
def hole(a,b,v):
    global au
    au*=1-(1-v)*np.clip((t-a)/.08,0,1)*np.clip((b-t)/.03,0,1)
au=np.ones(n);hole(w(7,9)-.3,w(7,12),.35);hole(w(9,10)-.1,w(9,11)+.7,.12);hole(w(0,8)-.2,w(0,8),.1)
bed=mu*.24*g*au+fx*.62*(.3+.7*g)
o=vo+bed;fade=np.clip(t/.01,0,1)*np.clip((D-t)/.35,0,1);o*=fade
r=lambda x:20*np.log10(np.sqrt(np.mean(x[env>.03]**2)));print('voice over bed dB',round(r(vo)-r(bed),1))
o*=.9/abs(o).max();o.astype('<f4').tofile('a.f32')
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','1','-i','a.f32','-af','loudnorm=I=-14:TP=-1.5:LRA=9','-ar','48000','-ac','2','a.wav'])
