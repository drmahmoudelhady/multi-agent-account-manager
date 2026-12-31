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
sew,plane,zap,stamp,copier,snap,calm,typ,clock,pages=[A(k) for k in('sew','plane','zap','stamp','copier','snap','calm','type','clock','pages')];shim=dec('../cov2/au/shimmer.mp3');drop=dec('../cov2/au/drop.mp3')
B=lambda k:dec(f'../cov/au/{k}.mp3');br,ri,sh=B('braam'),B('riser'),B('ship')
W=[L('whoosh/w2'),L('whoosh/w3'),L('whoosh/w1')];pop=L('pop/pop');boom=L('impact/boom');heart=L('impact/heart')
pk=lambda x:np.argmax(abs(x))/sr
stamp1=stamp[max(0,int((on(stamp)-.03)*sr)):][:int(.75*sr)]
add(fx,.05,sew,.6,.1);add(fx,w(0,3)-pk(pop),pop,.4);add(fx,w(0,5)-.1,W[0],.35);add(fx,w(0,10)-.1,shim,.3,.6);add(fx,w(0,11)-on(br),br,.7)
for k,(p,i) in enumerate([(1,0),(1,5),(1,10),(2,0),(2,6),(3,0),(4,0),(4,5),(5,0),(6,0),(7,0),(8,5),(9,0)]):x=W[k%3];add(fx,w(p,i)-pk(x),x,.25)
add(fx,w(1,5),plane,.4,.6);add(fx,w(1,14)-.05,sew,.45);add(fx,w(1,14),snap,.2)
add(fx,w(2,4),shim,.4,.6);add(fx,w(2,10)-on(boom),boom,.4);add(fx,w(2,10),shim,.35,.6)
add(fx,w(3,8)-.05,zap,.55);add(fx,w(3,8)-on(br),br,.55)
add(fx,w(4,2)-.03,stamp1,.8,.1);add(fx,w(4,4)-.03,stamp1,.95,.1)
add(fx,w(4,9)-pk(drop)+.2,drop,.7);add(fx,w(4,13)-.1,shim,.45,.6)
add(fx,w(5,0),copier,.4,.6);add(fx,w(5,10),shim,.35,.6)
add(fx,w(6,2)-on(boom),boom,.5);add(fx,w(6,8)-.05,zap,.35);add(fx,w(6,10)-on(snap),snap,.55);add(fx,w(6,11),calm,.32,.5)
add(fx,w(7,5),pages,.5);add(fx,w(7,8)+.2-on(br),br,.7)
add(fx,w(8,1)-on(boom),boom,.6);add(fx,w(8,3),typ,.35,.4);add(fx,w(8,6)-pk(pop),pop,.4);add(fx,w(8,6)+.28-pk(pop),pop,.4);add(fx,w(8,11)-on(snap),snap,.6)
add(fx,w(9,0)-on(boom),boom,.45);add(fx,w(9,1),clock,.42,.5);add(fx,w(9,4),pages,.3);add(fx,LE-on(br),br,.55,1.0)
mu=dec('au/music.mp3')[:n];mu=np.pad(mu,(0,n-len(mu)))
vo=np.zeros(n);add(vo,.12,dec('vo.wav'),.9)
env=uf(abs(vo),int(.18*sr));g=uf(1-.6*np.clip(env/.03,0,1),int(.15*sr))
def hole(a,b,v):
    global au
    au*=1-(1-v)*np.clip((t-a)/.08,0,1)*np.clip((b-t)/.03,0,1)
au=np.ones(n);hole(w(0,11)-.2,w(0,11),.1);hole(w(4,11)-.05,w(4,13),.25);hole(w(6,9)+.4,w(6,10),.15);hole(w(9,7)-.3,w(9,8),.3)
bed=mu*.24*g*au+fx*.62*(.3+.7*g)
o=vo+bed;fade=np.clip(t/.01,0,1)*np.clip((D-t)/.35,0,1);o*=fade
r=lambda x:20*np.log10(np.sqrt(np.mean(x[env>.03]**2)));print('voice over bed dB',round(r(vo)-r(bed),1))
o*=.9/abs(o).max();o.astype('<f4').tofile('a.f32')
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','1','-i','a.f32','-af','loudnorm=I=-14:TP=-1.5:LRA=9','-ar','48000','-ac','2','a.wav'])
