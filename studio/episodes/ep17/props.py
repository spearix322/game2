BG=[mkbug() for _ in range(13)]
SPOT=[(.42,-.52,0),(.8,-.42,0),(.5,-.95,0),(.98,-.8,0),(.22,-.98,0),(-.2,-.5,.8),(.72,-1.2,0),(-.98,-.7,0),(.62,-.12,0),(1.12,-.35,0),(-.62,-.38,.8),(-.8,-1.15,0),(.3,-1.35,0)]
def PROPS(t,d_,u,l,duck,toaster,onhead):
    for e in BG: show(e,False)
    if d_ in('q3','q4','q5'):
        a=WS('q3','two');b=LN[ID['q4']]['t0']+.25
        for k,e in enumerate(BG):
            t0=-9 if k==0 else a if k==1 else b+.27*(k-2)
            if t<t0: continue
            v=min(1,(t-t0)/.3);p=V(SPOT[k])
            if k: s=V(SPOT[(k-1)//2]);p=s.lerp(p,ease(v))+V((0,0,.35*math.sin(math.pi*v)))
            if k in(5,10): p.z+=.02*math.sin(t*11)
            walk(e,t,k,p,1.15*(.4+.6*v),0)
    if d_=='r4m':
        for k,e in enumerate(BG[:10]):
            t0=l['t0']+.35+.07*k;v=(t-t0)/.35
            if v<1: walk(e,t,k,V(SPOT[k])+V((0,0,.9*max(0,v)**1.5)),1.15*(1+.35*math.sin(math.pi*min(1,max(0,v*1.4))))*(1 if v<.5 else 2*(1-v)),max(0,v)*7)
def CAM(t,d_,u,l,sh,c,g,f_):
    if d_=='q4' and t>WS('q4','so')-.05: c=V((-.7,-3.25,1.85));g=V((.12,.35,.78));f_=34
    if d_=='q5' and t>WS('q5','more')-.06: f_=52;g=V((-.36,-.45,.66));c.x+=.35
    return c,g,f_
