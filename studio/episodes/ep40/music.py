# original four-on-the-floor track, 120 BPM: muffled intro, build-up from 5 s, drop at 9 s
B=.5;MG=.95;DKG=4;nb=int(D/B)+1;PRG=[(45,(57,60,64,67)),(41,(57,60,65,69)),(48,(55,60,64,67)),(43,(55,59,62,67))]
ly={k:np.zeros(n+R*4) for k in('kick','bass','ch','top','lead')}
saw=lambda f,t,de=0:sum(((t*f*(1+x)+.37*j)%1)*2-1 for j,x in enumerate((-de,0,de)))/3
for b in range(nb):
    t=b*B;root,ch=PRG[(b//4)%4];drop=t>=9;build=5<=t<9
    if not 8<=t<9:
        x=T(.32);add(ly['kick'],t,np.sin(2*np.pi*(48*x+13*(1-np.exp(-x*32))))*np.exp(-x*9),.62)
    if (b%2 or 0) and not 8<=t<9:
        x=T(.2);add(ly['top'],t,hp(lp(rng.standard_normal(len(x)),7000),1100)*np.exp(-x*22),.14 if t>=3 else .07)
    for s in range(4):
        x=T(.05);add(ly['top'],t+s*B/4,hp(rng.standard_normal(len(x)),8000)*np.exp(-x*(45 if s==2 else 110)),(.075 if s==2 else .03)*(1 if t>=3 else .5))
    for s,o in ((1,0),(2,0),(3,12 if b%2 else 0)):   # off-beat bass
        x=T(.13);f=hz(root-12+o);add(ly['bass'],t+s*B/4,(np.sin(2*np.pi*f*x)+.45*lp(saw(f,x,.004),900))*np.minimum(1,x/.004)*np.exp(-x*7),.26)
    for s in ((0,1.5) if b%4==0 else (.5,) if b%4==2 else (0,.75) if b%4==3 else ()):   # chord stabs
        x=T(.34);y=sum(saw(hz(m),x,.006) for m in ch);add(ly['ch'],t+s*B,lp(y,3600 if drop else 2200)*np.minimum(1,x/.004)*np.exp(-x*8),.055)
    if drop or build:
        for s,k in (((0,0),(.75,2),(1.5,3)) if b%2==0 else ((.25,1),(.5,2))):
            x=T(.28);f=hz(ch[k]+12);add(ly['lead'],t+s*B,(np.sin(2*np.pi*f*x+1.6*np.sin(4*np.pi*f*x)*np.exp(-x*12)))*np.exp(-x*9),.07 if drop else .035)
for k in range(16): x=T(.1);add(ly['top'],7+k*.125 if k<8 else 8+(k-8)*.125,hp(rng.standard_normal(len(x)),1500)*np.exp(-x*35),.03+.008*k)
x=T(2);w=rng.standard_normal(len(x));add(ly['top'],7,hp(w,2500)*(x/2)**2.5,.1);add(ly['top'],7,np.sin(2*np.pi*(250*x+220*x*x))*(x/2)**2,.03)
x=T(1.6);add(ly['top'],9,hp(rng.standard_normal(len(x)),4500)*np.exp(-x*3),.13)
tt=np.arange(n+R*4)/R;pump=.25+.75*np.minimum(1,((tt/B)%1)/.55)**1.3;pump[(tt>=8)&(tt<9)]=1
mus=(ly['bass']+ly['ch']+ly['lead'])*pump
m0=lp(mus+ly['top'],520)*1.5;m1=mus+ly['top'];x=np.clip((tt-2.8)/.25,0,1)*.7+np.clip((tt-5)/3.5,0,1)*.3   # the filter opens with each chapter
mu=(m0*(1-x)+m1*x+ly['kick'])*.55;mu*=np.where((tt>8.75)&(tt<9),.25,1)
