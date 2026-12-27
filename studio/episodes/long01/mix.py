import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
from scipy.signal import resample_poly
S=__import__('os').environ['STUDIO_WORK']+'/w/';R=48000;tl=json.load(open(S+'tl.json'));L=tl['lines'];D=tl['dur'];n=int(D*R);rng=np.random.default_rng(1)
v,_=sf.read(S+'voice.wav');v=resample_poly(v,2,1)[:n];v=np.pad(v,(0,n-len(v)))
lp=lambda x,f:sosfilt(butter(2,f,'low',fs=R,output='sos'),x);hp=lambda x,f:sosfilt(butter(2,f,'high',fs=R,output='sos'),x)
mu=np.zeros(n+R*4);fx=np.zeros(n+R*4)
def add(b,t,x,g=1): i=max(0,int(t*R));b[i:i+len(x)]+=x[:len(b)-i]*g
def T(d): return np.arange(int(d*R))/R
# original music: one theme, a different colour for each chapter
bt=60/100;hz=lambda m:440*2**((m-69)/12)
CH=[[46,53,58,62,65],[43,50,55,58,62],[48,55,60,63,67],[41,48,53,57,60]]
MN=[[43,50,55,58,62],[39,46,51,55,58],[48,55,60,63,67],[38,45,50,54,57]]
ID={l['id']:l for l in L};ts=lambda x:ID[x]['t0']
SEC=[('o',0,MN,0,1,1,0),('c1',ts('ch1'),CH,0,1,1,1),('c2',ts('ch2'),CH,2,1,1,2),('c3',ts('ch3'),CH,0,1,1,0),('c4',ts('ch4'),CH,-2,1,1,1),('c5',ts('ch5'),CH,3,1,1,2),('c6',ts('ch6'),MN,0,1,1,3),('c7',ts('ch7'),MN,2,0,0,3),('c7b',ts('g2'),MN,2,1,1,3),('d',ts('dawn'),CH,0,0,1,1),('e',ts('h3'),CH,2,1,1,2)]
def sec(t): return [q for q in SEC if q[1]<=t+.02][-1]
bar=0;t0=0
starts=[q[1] for q in SEC]+[D]
for si,(nm,a,PR,tr,dr,ba_,arp) in enumerate(SEC):
    end=starts[si+1];b=0;t0=a
    while t0<end-.05:
        c=[m+tr for m in PR[b%4]];lim=lambda st:t0+st*bt<end-.05
        for st in (0,1.5,2.5):
            if not lim(st): continue
            for m in c[1:]:
                t=T(1.6);x=(np.sin(2*np.pi*hz(m)*t)+.35*np.sin(4*np.pi*hz(m)*t)*np.exp(-t*5))*np.exp(-t*(2.6 if dr else 1.8))*np.minimum(1,t/.008);add(mu,t0+st*bt,x,.05)
        if ba_:
            for st in (0,1.5,2,3.25):
                if lim(st): t=T(.45);r_=c[0]-12 if c[0]>42 else c[0];add(mu,t0+st*bt,np.sin(2*np.pi*hz(r_)*t)*np.exp(-t*5)*np.minimum(1,t/.01),.2)
        if dr:
            for st in (0,1.75,2):
                if lim(st): t=T(.25);add(mu,t0+st*bt,np.sin(2*np.pi*(45*t+9*(1-np.exp(-t*28))))*np.exp(-t*14),.42)
            for st in (1,3):
                if lim(st): t=T(.16);add(mu,t0+st*bt,hp(rng.standard_normal(len(t)),1400)*np.exp(-t*28),.075)
            for st in range(8):
                if lim(st*.5): t=T(.05);add(mu,t0+(st*.5+(.06 if st%2 else 0))*bt,hp(rng.standard_normal(len(t)),7000)*np.exp(-t*90),.035)
        pat={0:(),1:((2.5,3),(3,4),(3.5,2)) if b%2 else (),2:((0,2),(.5,3),(1,4),(2,3),(2.5,4)) if b%2==0 else ((3,4),(3.5,3)),3:((0,4),(2,3)) if b%2==0 else ((1,2),(3,3))}[arp]
        for st,k_ in pat:
            if lim(st): t=T(.7);add(mu,t0+st*bt,(np.sin(2*np.pi*hz(c[k_]+12)*t)+.3*np.sin(6*np.pi*hz(c[k_]+12)*t)*np.exp(-t*14))*np.exp(-t*6),.032)
        b+=1;t0+=4*bt
mu=lp(mu,6500)
def key(t): x=T(.03);add(fx,t,hp(rng.standard_normal(len(x)),1500)*np.exp(-x*220),rng.uniform(.09,.16))
def whoosh(t): 
    x=T(.32);w=np.sin(np.pi*x/.32)**2;add(fx,t-.16,lp(hp(rng.standard_normal(len(x)),500),3500)*w,.09)
def ding(t,a=1318.5,b=1975.5): 
    x=T(.7);add(fx,t,np.sin(2*np.pi*a*x)*np.exp(-x*7),.09);add(fx,t+.08,np.sin(2*np.pi*b*x)*np.exp(-x*6),.09)
def pop(t): x=T(.09);add(fx,t,np.sin(2*np.pi*(380*x+2600*x*x))*np.exp(-x*35),.2)
def err(t): x=T(.28);add(fx,t,np.sign(np.sin(2*np.pi*150*x))*np.exp(-x*9)+0*x,.06)
def W(n,w,k=0): return [q[1] for q in ID[n]['words'] if q[0].lower().strip('.,!?:')==w.strip('.')][k]
def typing(a,k,d): [key(a+j*d/k+rng.uniform(-.01,.01)) for j in range(k)]
def sweep(t,up=1,d=.7): x=T(d);f=(300*x+(1500*x*x/d)) if up else (1500*x-600*x*x/d);add(fx,t,np.sin(2*np.pi*f)*np.sin(np.pi*x/d)**2,.05)
def boom(t): x=T(.6);add(fx,t,np.sin(2*np.pi*(38*x+10*(1-np.exp(-x*18))))*np.exp(-x*6),.5)
def quack(t):
    x=T(.17);f=430-600*x;s_=np.sign(np.sin(2*np.pi*np.cumsum(f)/R))*np.minimum(1,x/.01)*np.exp(-x*9);add(fx,t,lp(hp(s_,700),2300),.13)
def crash(t): [add(fx,t+q,np.sin(2*np.pi*f*T(.12))*np.exp(-T(.12)*40),.2) for q,f in((0,330),(.13,260),(.2,410),(.31,220))]
def alarm(a,b):
    k=0
    while a+k*.92<b: x=T(.4);add(fx,a+k*.92,np.sin(2*np.pi*(620+60*np.sin(2*np.pi*2.5*x))*x)*np.sin(np.pi*x/.4),.018);k+=1
alarm(.1,ts('o4')+.9)
[pop(ts('o1')+.15+.62*k) for k in range(6)];quack(W('o1','duck'));err(W('o2','good'));boom(W('o4','seven'))
sweep(W('o4','rewind'),0,.9)
for k in range(1,8): whoosh(ts(f'ch{k}'));boom(ts(f'ch{k}')+.12);ding(ts(f'ch{k}')+.5,880,1174.7)
whoosh(ts('dawn'));ding(ts('dawn')+.4,1046.5,1568)
for l in L:
    if l['shot'][:2]=='s_': whoosh(l['t0']-.05)
pop(W('a1','toast'));ding(W('a1','coin'));sweep(W('a1','rocket')+.1,1,.9);ding(W('a2','idea'));boom(ts('a3')+.7)
[key(W('a4','press')+.3*k) for k in range(4)];ding(W('a4','plan'));pop(W('a4','read'));pop(W('a4','read')+.75)
typing(W('a5',"what's"),20,1.3);typing(W('a5',"what's",1),18,1.4);[err(W('a5','cut')+.12+.3*k) for k in range(3)];ding(W('a5','approve'))
[pop(W('a5b','build')+.3*k) for k in range(3)];key(W('a5b','test')+.95);ding(W('a5b','test')+1.05)
pop(W('b2','hi'));err(W('b3','wrote'));typing(W('b4','/init'),6,.6);[key(W('b4','look')+.38*k) for k in range(3)];ding(W('b4','write'))
typing(W('b5','blue'),14,.7);typing(W('b5','run'),14,.7);typing(W('b5','never')-.3,14,.7);ding(W('b5','read'));pop(ts('b6'))
crash(ID['c1']['t1']-.05);boom(ts('c2'));pop(W('c3','save'));typing(W('c4','git'),9,.55);typing(W('c4','git',1),18,.85);sweep(W('c4','saving'),1,1);ding(W('c4','saving')+1);boom(W('c4','boss'))
typing(W('c5','git'),13,.8);[pop(W('c5','back')-.5+.15*k) for k in range(3)];typing(W('c5','/rewind'),9,.6);sweep(W('c5','/rewind')+.6,0,.6);ding(W('c5','earlier'))
err(W('d1','broken'));pop(W('d2','training'));ding(W('d3','context7'));pop(W('d3','current'));typing(W('d3','use'),12,.8)
pop(W('d4','next.js'));err(W('d4','proxy'));ding(W('d4','proxy')+.2);typing(W('d4','run'),9,.6);ding(W('d4','run')+1.3)
[key(ts('e1')+.18*k) for k in range(8)];quack(ts('e1')+1.55);quack(ts('e2')-.12);boom(W('e2','key'));err(W('e3','secret'));key(W('e3','network'));boom(W('e3','read'))
err(W('e4','revoke'));ding(W('e4','new'));pop(W('e4','server'));typing(W('e4','environment'),14,.8);ding(W('e4','.env'));pop(W('e6','revoke'))
quack(ts('f1')-.05);quack(W('f2','open'));[key(W('f3','row')+.55*k) for k in range(3)];[ding(W('f3','row')+.03+.55*k,1046+130*k,1568+190*k) for k in range(3)];typing(W('f3','only')-.6,24,1.3)
pop(W('f3b','sign'));ding(W('f3b','read'));pop(W('f3b','second'));ding(W('f3b','try',1));pop(W('f4','server')-.3);err(W('f4','skip'));boom(W('f4','skip')+.45)
key(W('f5','bye')+.15);ding(W('f5','bye')+.15);quack(ID['f5']['t1']-.15)
pop(W('g2','quiet'));ding(W('g3','sentry'));err(W('g3','error'));ding(W('g3','error')+.6);pop(W('g3','claude'));typing(W('g3','broke')-.35,24,1.4)
pop(W('g4','error'));pop(W('g4','cause'));[ding(W('g4',w),1046+120*k,1568+180*k) for k,w in enumerate(('fix','save','ship'))]
pop(W('h2','protect'));[ding(W('h3',w),880*2**(s_/12),1318*2**(s_/12)) for w,s_ in zip(('plan','write','save','use','hide','lock','watch'),(0,2,4,5,7,9,11))]
[key(ts('h4')+.15*k) for k in range(5)];ding(W('h4','paying')+.1);pop(W('h4','paying')+.12);quack(W('h4','paying')+.45);quack(ID['h5']['t1']+.25);quack(ID['h5']['t1']+.55)
env=lp(np.abs(v),4);duck=1/(1+10*np.clip(env,0,1))
fade=np.minimum(1,(D-np.arange(n)/R)/.6)
x=v*1.0+mu[:n]*duck*.55+fx[:n]*.8;x=np.tanh(x*fade*1.1)
sf.write(S+'mix.wav',np.stack([x,x],1),R)
a=env>.03;q=lambda y:20*np.log10(np.sqrt(np.mean(y**2))+1e-9);print('voice',q(v[a]),'music under voice',q((mu[:n]*duck*.55)[a]),'music alone',q((mu[:n]*duck*.55)[~a]),'fx',q(fx[:n]*.8))
