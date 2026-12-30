XM=[mkmini(c) for c in('bot','mug')];XP=mkpage();XQ=[mkpage(),mkpage()]
XD=[emp('xd',None,(0,0,0)) for _ in range(2)]
for e,c,n in zip(XD,('bot','mug'),('LOGIN','PAY')): box('xd1',M['lamp'],e,(0,0,.02),(.46,.44,.04),.015);box('xd2',M['lamp'],e,(0,.21,.17),(.46,.03,.32),.015);box('xd3',M[c],e,(0,-.225,.05),(.4,.02,.13),.01);txt('xd4',n,M['white'],e,(0,-.238,.05),.085)
def PROPS(t,d_,u,l,duck,toaster,onhead):
    on=d_ in('q3','q4','r3m');[show(e,False) for e in XD+XQ+[XP]];[show(e,on) for e in XM]
    if d_ in('q3','q4'):
        s=WS('q4','then') if d_=='q4' else 9e9;o=.07*math.sin(t*9);jit=.03*math.sin(t*31);won=t>s
        if not won:
            put(XM[0],(.2+o,-.78,.02*abs(math.sin(t*14))),1.0,(0,-.22+jit,.35));put(XM[1],(.88+o,-.74,.02*abs(math.cos(t*14))),1.0,(0,.22-jit,-.35));put(XP,(.54+o,-.82,.27),.95,(1.45,.12*math.sin(t*9),0));XP.scale=(1.0+.08*abs(math.sin(t*9)),.95,1)
        else:
            v=t-s;k=min(1,v/.4);put(XM[0],(.2-.12*k,-.85,.25*math.sin(math.pi*k)*1),1.0,(0,-1.5*k,.35));put(XM[1],(.62,-.7,.1*abs(math.sin(t*9))),1.1,(0,.1*math.sin(t*9),-.1));put(XP,(.62,-.74,.66+.1*abs(math.sin(t*9))),.95,(1.35,.1*math.sin(t*7),0))
    if d_=='r3m':
        for k in(0,1):
            x=(.24,.78)[k];put(XD[k],(x,-.6,0),1.0*(pop(u/.25)),(0,0,(.12,-.12)[k]));put(XM[k],(x,-.6,.05+.07*abs(math.sin(t*8+k*1.5))),.88,(0,.06*math.sin(t*8+k),(.3,-.3)[k]))
def CAM(t,d_,u,l,sh,c,g,f_):
    if d_=='q4' and t>WS('q4','one')-.06: c=V((-.4,-3.0,1.5));g=V((.2,.3,.62));f_=35
    if sh=='two' and not(d_=='q4' and f_>33.5): c.x+=.12;g.x+=.13
    return c,g,f_
