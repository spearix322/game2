import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
from scipy.signal import resample_poly
S=__import__('os').environ['STUDIO_WORK']+'/w/';R=48000;tl=json.load(open(S+'tl.json'));L=tl['lines'];D=tl['dur'];n=int(D*R);rng=np.random.default_rng(1)
v,_=sf.read(S+'voice.wav');v=resample_poly(v,2,1)[:n];v=np.pad(v,(0,n-len(v)))
lp=lambda x,f:sosfilt(butter(2,f,'low',fs=R,output='sos'),x);hp=lambda x,f:sosfilt(butter(2,f,'high',fs=R,output='sos'),x)
mu=np.zeros(n+R*4);fx=np.zeros(n+R*4)
def add(b,t,x,g=1): i=max(0,int(t*R));b[i:i+len(x)]+=x[:len(b)-i]*g
def T(d): return np.arange(int(d*R))/R
# original loop, 106 bpm
bt=60/106;ch=[[45,52,57,61,64],[42,49,54,57,61],[38,45,50,54,57],[40,47,52,56,59]];hz=lambda m:440*2**((m-69)/12)
for b in range(int(D/bt/4)+1):
    t0=b*4*bt;c=ch[b%4]
    for st in (0,1.5,2.5):
        for m in c[1:]:
            t=T(1.6);x=(np.sin(2*np.pi*hz(m)*t)+.35*np.sin(4*np.pi*hz(m)*t)*np.exp(-t*5))*np.exp(-t*2.6)*np.minimum(1,t/.008);add(mu,t0+st*bt,x,.05)
    for st in (0,1.5,2,3.25): t=T(.45);add(mu,t0+st*bt,np.sin(2*np.pi*hz(c[0]-12 if c[0]>42 else c[0])*t)*np.exp(-t*5)*np.minimum(1,t/.01),.2)
    for st in (0,1.75,2): t=T(.25);add(mu,t0+st*bt,np.sin(2*np.pi*(45*t+9*(1-np.exp(-t*28))))*np.exp(-t*14),.42)
    for st in (1,3): t=T(.16);add(mu,t0+st*bt,hp(rng.standard_normal(len(t)),1400)*np.exp(-t*28),.075)
    for st in range(8): t=T(.05);add(mu,t0+(st*.5+(.06 if st%2 else 0))*bt,hp(rng.standard_normal(len(t)),7000)*np.exp(-t*90),.035)
    if b%2: 
        for j,m in enumerate((76,81,85)): t=T(.5);add(mu,t0+(2.5+j*.5)*bt,np.sin(2*np.pi*hz(m)*t)*np.exp(-t*7),.03)
mu=lp(mu,6500)
def key(t): x=T(.03);add(fx,t,hp(rng.standard_normal(len(x)),1500)*np.exp(-x*220),rng.uniform(.09,.16))
def whoosh(t): 
    x=T(.32);w=np.sin(np.pi*x/.32)**2;add(fx,t-.16,lp(hp(rng.standard_normal(len(x)),500),3500)*w,.09)
def ding(t,a=1318.5,b=1975.5): 
    x=T(.7);add(fx,t,np.sin(2*np.pi*a*x)*np.exp(-x*7),.09);add(fx,t+.08,np.sin(2*np.pi*b*x)*np.exp(-x*6),.09)
def pop(t): x=T(.09);add(fx,t,np.sin(2*np.pi*(380*x+2600*x*x))*np.exp(-x*35),.2)
def err(t): x=T(.28);add(fx,t,np.sign(np.sin(2*np.pi*150*x))*np.exp(-x*9)+0*x,.06)
W=lambda i,w,k=0:[q[1] for q in L[i]['words'] if q[0].lower().strip('.,!?')==w][k]
for i in(2,5,6,7,8): whoosh(L[i]['t0']-.05)
def typing(a,d,k): [key(a+j*d/k+rng.uniform(-.01,.01)) for j in range(k)]
def clunk(t,g=.4): x=T(.35);add(fx,t,np.sin(2*np.pi*(62*x+3*(1-np.exp(-x*40))))*np.exp(-x*13)+.25*np.sin(2*np.pi*340*x)*np.exp(-x*30),g)
def quack(t):
    for k in(0,.17): x=T(.13);add(fx,t+k,np.sign(np.sin(2*np.pi*(430-700*x)*x))*np.sin(np.pi*x/.13)*(.6+.4*np.sin(2*np.pi*60*x)),.05)
clunk(.2);quack(W(1,'where'));err(W(2,'skip'));typing(W(2,'talk')-.2,1.0,20);err(L[2]['t1']+.05)
typing(W(5,'describe')-.1,1.4,24);pop(W(5,'zod'))
typing(W(6,'check')-.1,.9,16);err(W(6,'reject')-.05)
err(W(7,'look')-.05);pop(W(7,'yourself'));ding(L[7]['t1'])
[clunk(W(8,'server')+.2+.1*k,.3) for k in range(2)];quack(W(8,'decides')+.35);ding(L[8]['t1']+.25)
env=lp(np.abs(v),4);duck=1/(1+10*np.clip(env,0,1))
fade=np.minimum(1,(D-np.arange(n)/R)/.6)
x=v*1.0+mu[:n]*duck*.55+fx[:n]*.8;x=np.tanh(x*fade*1.1)
sf.write(S+'mix.wav',np.stack([x,x],1),R)
a=env>.03;q=lambda y:20*np.log10(np.sqrt(np.mean(y**2))+1e-9);print('voice',q(v[a]),'music under voice',q((mu[:n]*duck*.55)[a]),'music alone',q((mu[:n]*duck*.55)[~a]),'fx',q(fx[:n]*.8))
