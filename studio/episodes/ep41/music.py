# original chiptune, 140 BPM: thin and sad at first, one layer more with every level
B=60/140;MG=.62;DKG=7;nb=int(D/B)+1
sq=lambda f,t,d=.5:np.where((t*f)%1<d,1.,-1.);tri=lambda f,t:2*np.abs(2*((t*f)%1)-1)-1
MI=[(45,(57,60,64)),(41,(57,60,65)),(38,(57,62,65)),(40,(56,59,64))];MA=[(48,(60,64,67)),(43,(59,62,67)),(45,(60,64,69)),(41,(60,65,69))]
T1=ts('r1');T2=next(q[1] for q in ID['r2']['words'] if q[0]=='juice!');T3=ts('r3');TY=ts('y1');TE=ID['y3']['words'][-1][2]+.25
MEL=[[72,None,76,79,None,76,72,None],[71,None,74,79,None,74,71,74],[72,76,None,81,79,None,76,None],[77,None,76,74,None,72,74,None]]
for b in range(nb):
    t=b*B
    if t>=TE: break
    lv=0 if t<T1-.1 else 1 if t<T2-.1 else 2 if t<T3-.1 else 3
    r,c=(MI if lv==0 else MA)[(b//4)%4];q=b%4
    for s in range(2):
        x=T(B/2*.9);o=0 if lv<2 or s==0 else 12;add(mu,t+s*B/2,tri(hz(r+o),x)*np.minimum(1,x/.004)*np.minimum(1,(B/2*.9-x)/.01),.14 if lv else .07)
    if lv==0:
        if q in(0,2): x=T(.3);add(mu,t,sq(hz(c[(b//2)%3]),x,.25)*np.exp(-x*7),.04)
    else:
        for s in range(4): x=T(B/4);add(mu,t+s*B/4,sq(hz(c[s%3]+(12 if lv>1 else 0)),x,.125)*np.exp(-x*16),.035)
        for s in range(2):
            m=MEL[(b//4)%4][q*2+s]
            if m and lv>1: x=T(B*.48);add(mu,t+s*B/2,sq(hz(m)*(1+.004*np.sin(2*np.pi*6*x)),x,.25)*np.exp(-x*4),.045)
        x=T(.12)
        if q in(0,2): add(mu,t,np.sin(2*np.pi*(55*x+8*(1-np.exp(-x*40))))*np.exp(-x*18),.4)
        else: nz=np.repeat(rng.uniform(-1,1,len(x)//6+1),6)[:len(x)];add(mu,t,nz*np.exp(-x*30),.09)
        if lv>1:
            for s in range(2): x=T(.03);add(mu,t+s*B/2,hp(rng.standard_normal(len(x)),8000)*np.exp(-x*120),.03)
for k,m in enumerate((72,76,79,84,79,84)): x=T(.5 if k==5 else .12);add(mu,TE+k*.11,(sq(hz(m),x,.25)+.5*tri(hz(m-12),x))*np.exp(-x*(4 if k==5 else 6)),.08)
mu=lp(mu,9000)
