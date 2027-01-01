import sys as _s;_s.path.insert(0,__import__('os').environ['EP']+'/../../pixel');import scenes as G
sq8=lambda f,x:np.sign(np.sin(2*np.pi*np.cumsum(np.broadcast_to(f,x.shape))/R))
def jump(t,g=1): x=T(.14);add(fx,t,lp(sq8(260+2600*x,x)*np.exp(-x*10),6000),.045*g)
def stomp(t,g=1):
    x=T(.16);nz=np.repeat(rng.uniform(-1,1,len(x)//8+1),8)[:len(x)];add(fx,t,nz*np.exp(-x*26),.13*g);add(fx,t,sq8(320*np.exp(-x*14)+50,x)*np.exp(-x*16),.09*g)
def coin(t,g=1):
    x=T(.07);add(fx,t,sq8(988.,x),.04*g);x=T(.3);add(fx,t+.07,sq8(1319.,x)*np.exp(-x*9),.04*g)
def up8(t):
    for k,f in enumerate((523,659,784,1047)): x=T(.09);add(fx,t+k*.06,sq8(float(f),x)*np.exp(-x*9),.05)
def down8(t):
    for k,f in enumerate((392,330,262)): x=T(.16);add(fx,t+k*.14,sq8(float(f),x)*np.exp(-x*6),.05)
def blip(t): x=T(.05);add(fx,t,sq8(700.,x)*np.exp(-x*30),.06)
for h in G.ST_['r1']: jump(h-.34);stomp(h,.5)
for h in G.ST_['r2']: jump(h-.34);stomp(h,1 if h<W('r2','sound')-.1 else 1.5);h>=W('r2','sound')-.1 and coin(h+.03)
for k in('r2m','r3'): [(jump(h-.3,.6),stomp(h,.9),coin(h+.03,.6)) for h in G.ST_[k] if h<ID[k]['t1']+.1]
down8(W('q1','boring')+.1);[blip(W('q2','twelve')+.06*k) for k in range(12)];down8(W('q2','fun'));blip(W('q3','crafting'));blip(W('q3','map'));err(W('q4','asked'));up8(W('q4','fix'))
for k in('r1','r2','r3','r4','r5'): up8(ts(k)-.02)
typing(ts('r1')+.65,16,1.3);[stomp(W('r1','delete')+.08*k,1.1) for k in range(4)];coin(W('r2','shake')+.1,.5)
err(W('r4','nothing'));down8(W('r4','quit'));stomp(W('r4','fix'),1.4);coin(W('r4','fix')+.1);blip(W('r5','zip'));blip(W('r5','index.html'));sweep(W('r5','upload'),1,.8);coin(W('r5','itch.io'));up8(W('r5','now'));coin(W('y1','beat'));up8(W('y2','hire'));[blip(ts('y3')+.1+.13*k) for k in range(5)];coin(W('y3','save'))
