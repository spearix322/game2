CB=mat('cardb','#c98f4e',.8,0);CB2=mat('cardb2','#a8713a',.8,0)
PK=emp('pk',None,(.52,-.5,0));box('pk1',CB,PK,(0,0,.25),(.62,.52,.5),.015);box('pk2',M['lamp'],PK,(0,-.262,.25),(.1,.006,.5),0);box('pk3',M['white'],PK,(-.02,-.268,.27),(.52,.008,.24),.004);PKT=txt('pk4','toast-\nsuper-fast',M['ink'],PK,(-.02,-.274,.27),.105);box('pk5',M['slot'],PK,(0,0,.503),(.56,.46,.006),0)
FL={s:emp('fl',PK,(s*.31,0,.5)) for s in(-1,1)}
for s in(-1,1): box('fl1',CB2 if s>0 else CB,FL[s],(-s*.155,0,.008),(.31,.52,.014),.003)
BG=[mkbug() for _ in range(8)]
SPOT=[(.52,-.5,.5),(.12,-.98,0),(.98,-.75,0),(.55,-1.05,0),(.95,-.3,.0),(-.55,-.5,.8),(.3,-1.3,0),(-.95,-.75,0)]
def PROPS(t,d_,u,l,duck,toaster,onhead):
    for e in BG: show(e,False)
    show(PK,d_ in('q3','q4','r4m'));o=0;PK.location=(.52,-.5,0);PK.rotation_euler=(0,0,-.1);PK.scale=(1,)*3
    if d_=='q3':
        v=min(1,u/.35);z=1.6*(1-v*v);sq=1-.18*math.sin(min(1,max(0,(u-.35)/.2))*math.pi);sh_=(u>.9)*.035*abs(math.sin((u-.9)*5));PK.location=(.52,-.5,z);PK.scale=(1,1,sq);PK.rotation_euler=(0,sh_*math.sin(t*46),-.1)
    if d_=='q4':
        a=WS('q4','published')-.1;o=pop((t-a)/.3) if t>a else 0
        if t<a: PK.rotation_euler=(0,.05*math.sin(t*46),-.1)
        b=WS('q4','with')-.55
        for k,e in enumerate(BG):
            t0=b+.17*k;v=(t-t0)/.45
            if v>0: v=min(1,v);p=V((.52,-.5,.35)).lerp(V(SPOT[k]),ease(v))+V((0,0,.55*math.sin(math.pi*v)*(k>0)));walk(e,t,k,p,1.1*(.35+.65*v))
    if d_=='r4m': w=max(0,u-.45);PK.location=(.52+2.6*w*w,-.5,.1*abs(math.sin(u*14))*(u<.45)+2.6*w);PK.rotation_euler=(0,5*w,-.1-3*w)
    for s in(-1,1): FL[s].rotation_euler=(0,s*2.1*o,0)
def CAM(t,d_,u,l,sh,c,g,f_):
    if d_=='q4' and t>WS('q4','with')-.06: c=V((-.55,-3.1,1.75));g=V((.14,.3,.7));f_=34
    return c,g,f_
