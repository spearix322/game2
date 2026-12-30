XC=mat('xmini','#9aa3b8',.3,.7);XM=[mkmini(XC,'red') for _ in range(9)]
XG=emp('xg',None,(.42,-.8,0));[cyl('xg1',M['chr'],XG,(x,0,.3),.03,.6,bev=.01) for x in(-.42,.42)];[sph('xg2',M['gold'],XG,(x,0,.63),.05) for x in(-.42,.42)];XA=emp('xa',XG,(0,0,.3));box('xg3',M['white'],XA,(0,0,0),(.8,.04,.14),.02)
for k in range(5): box('xg4',M['red'],XA,(-.32+.16*k,-.002,0),(.07,.044,.145),.004,(0,.35,0))
SP_=[(.2,-.95),(.55,-.95),(.88,-.9),(.3,-.65),(.62,-.6),(.95,-.55),(.42,-.32),(.75,-.28),(1.05,-.25)]
def PROPS(t,d_,u,l,duck,toaster,onhead):
    [show(e,False) for e in XM];show(XG,d_=='r3m')
    if d_ in('q3','q4'):
        T=t-LN[ID['q3']]['t0']
        for k,e in enumerate(XM):
            v=(T+.25-.28*k)/.8
            if v<=0: continue
            x,y=SP_[k];v=min(1,v);b=abs(math.sin(t*8+k*.0))
            put(e,(lp_(x+1.3,x,ease(v)),y,.06*b),.95,(0,.1*math.sin(t*8),(-1.3*(1-v)+.12*math.sin(t*3+k))))
    if d_=='r3m':
        d=ease((u-.05)/.2);XG.location=(.44,-.85,1.1*(1-d));XG.rotation_euler=(0,.05*math.sin(t*40)*max(0,1-abs(u-.55)*2.5),0)
        for k,e in enumerate(XM[:6]):
            x,y=((.18,-.45),(.45,-.45),(.72,-.45),(.3,-.12),(.6,-.12),(.88,-.12))[k];put(e,(x,y+.0,.03*abs(math.sin(t*9+k))),.95,(.12*math.sin(t*9+k),0,.3*math.sin(t*5+k*2)))
def CAM(t,d_,u,l,sh,c,g,f_):
    if d_=='q4' and t>WS('q4','so')-.06: c=V((-.45,-3.2,1.95));g=V((.24,.2,.6));f_=33
    elif sh=='two': c.x+=.08;g.x+=.09
    return c,g,f_
