XP=[mkpage() for _ in range(30)];random.seed(9)
XQ=[(random.uniform(-.05,1.15),random.uniform(-1.25,-.3),random.uniform(-3,3),random.uniform(0,1),random.uniform(-1,1)) for _ in XP]
def PROPS(t,d_,u,l,duck,toaster,onhead):
    for e in XP: show(e,False)
    if d_ in('q3','q4'):
        T=t-LN[ID['q3']]['t0'];n=0
        for k,e in enumerate(XP):
            x,y,r,s,w=XQ[k];v=(T+.75-.13*k)/.8
            if v<=0: continue
            z0=.012+.011*k;f=max(0,1-v);show(e,True);e.location=(x+.18*math.sin(v*6+k)*f,y,z0+2.1*f);e.rotation_euler=(1.0*f*math.sin(v*7+k)+(1-f)*.03*w,.9*f*math.cos(v*5+k),r+2*f);e.scale=(1.1,)*3
        show(BU,True);BU.location=(.5,-.62,.12+.004*n);BU.scale=(1.15,)*3;BU.rotation_euler=(0,0,-.12);show(BG_,False);BB.scale=(.15,.13,.1)
    if d_=='r4m':
        show(BU,True);show(BG_,False);BU.location=(.25,-.8,0);BU.scale=(1.1*max(.01,pop(u/.25)),)*3;BB.scale=(.15,.13,.1*(1-.35*max(0,1-abs(u-.75)/.15)));e=XP[0];show(e,True);v=pop((u-.15)/.3) if u>.15 else 0;e.scale=(max(.01,2.1*v),)*3;e.location=(.7,-.5,.46+.02*math.sin(t*5));e.rotation_euler=(1.4,.05*math.sin(t*4),-.15)
def CAM(t,d_,u,l,sh,c,g,f_):
    if d_=='q4' and t>WS('q4','everything')-.06: c=V((-.55,-3.1,1.85));g=V((.18,.3,.62));f_=33
    if d_=='q4' and t>WS('q4','even')-.06: c=V((.6,-3.2,.7));g=V((.16,.3,.75));f_=33
    return c,g,f_
