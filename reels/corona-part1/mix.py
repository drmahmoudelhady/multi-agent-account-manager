import numpy as np,subprocess,json
from scipy.ndimage import uniform_filter1d as uf
sr=44100;P=json.load(open('words.json'));LE=P[-1][-1][2]+.08;D=round(LE+1.5,1);n=int(sr*D);t=np.arange(n)/sr
P=json.load(open('words.json'));w=lambda p,i:P[p][i][1]
def dec(f,flt=None,norm=1):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f]+(['-af',flt] if flt else [])+['-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float);return x/abs(x).max() if norm else x
fx=np.zeros(n)
def add(o,s,x,v,fade=.02):
    if s<0:x=x[int(-s*sr):];s=0
    i=int(s*sr);m=min(len(x),n-i);x=x[:m].copy();f=min(int(fade*sr),m);x[-f:]*=np.linspace(1,0,f);o[i:i+m]+=x*v
A=lambda k,**q:dec(f'au/{k}.mp3',**q);L=lambda p:dec('../sfxlib/generados/'+p+'.wav')
on=lambda x:np.argmax(abs(x)>.25)/sr
br,st,no,co,sh,sw,ri,pen,mk,room=[A(k) for k in('braam','stamp','notif','cough','ship','swarm','riser','pen','marker','room')]
W=[L('whoosh/w2'),L('whoosh/w3'),L('whoosh/w1')];pop=L('pop/pop');boom=L('impact/boom');heart=L('impact/heart')
add(fx,0,no,.3);add(fx,.35,pop,.25);add(fx,w(0,4)-.05,boom,.55)
cuts=[w(0,5),w(2,0),w(3,0),w(3,8),w(5,0),w(5,2),w(7,0),w(9,0)]
for k,s in enumerate(cuts):x=W[k%3];add(fx,s-np.argmax(abs(x))/sr,x,.28)
add(fx,w(1,2)-on(br),br,.5);add(fx,w(1,0),room,.2,.4)
add(fx,w(3,12)+.1,mk,.7);add(fx,w(3,12)-on(boom),boom,.5)
for i in(4,9,11):add(fx,w(4,i),no if i==4 else pop,.28)
add(fx,w(5,0),sw,.33,.5);add(fx,w(5,2),room,.22,.5);add(fx,w(5,9),pen,.4);add(fx,w(5,13)-np.argmax(abs(st))/sr,st,.95);add(fx,w(5,13),boom,.4)
add(fx,w(6,0),heart,.4);add(fx,w(6,13)-len(ri)/sr-.12,ri,.3);add(fx,w(6,13)-on(br),br,.85)
add(fx,w(7,9),heart,.45)
e=uf(abs(co),2000);pk=np.argmax(e[:len(e)//2])/sr;add(fx,w(8,2)-pk+.0,co,.5)
add(fx,w(9,9),boom,.6);add(fx,w(9,9)+.1,heart,.4)
add(fx,w(10,2)-.2,sh,.42,1);add(fx,w(10,8)-len(ri)/sr,ri,.2);add(fx,LE-on(br),br,.6,1.0)
mu=dec('au/music.mp3')[:n];mu=np.pad(mu,(0,n-len(mu)))
vo=np.zeros(n);add(vo,.12,dec('vo.wav'),.9)
env=uf(abs(vo),int(.18*sr));g=uf(1-.6*np.clip(env/.03,0,1),int(.15*sr))
def hole(a,b,v):
    global au
    au*=1-(1-v)*np.clip((t-a)/.08,0,1)*np.clip((b-t)/.03,0,1)
au=np.ones(n);hole(w(6,10)+.45,w(6,13),.12);hole(w(8,0),w(8,2)+.6,.3);hole(w(1,2)-.18,w(1,2),.1)
bed=mu*.24*g*au+fx*.62*(.3+.7*g)
o=vo+bed;fade=np.clip(t/.01,0,1)*np.clip((D-t)/.35,0,1);o*=fade
r=lambda x:20*np.log10(np.sqrt(np.mean(x[env>.03]**2)));print('voice over bed dB',round(r(vo)-r(bed),1))
o*=.9/abs(o).max();o.astype('<f4').tofile('a.f32')
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','1','-i','a.f32','-af','loudnorm=I=-14:TP=-1.5:LRA=9','-ar','48000','-ac','2','a.wav'])
