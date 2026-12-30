XG=emp('xg',None,(.78,-.72,0));box('xg1',M['ink'],XG,(0,0,.24),(.17,.17,.48),.03);sph('xg2',M['red'],XG,(0,-.02,.52),.06);XA=emp('xa',XG,(0,-.1,.4));box('xg3',M['white'],XA,(-.42,0,0),(.86,.04,.09),.015)
for k in range(5): box('xg4',M['red'],XA,(-.1-.17*k,-.002,0),(.075,.044,.094),.004,(0,.35,0))
XB=emp('xb',None,(0,0,0));box('xb1',M['steel'],XB,(0,0,.32),(.4,.32,.5),.09);[box('xb2',M['ink'],XB,(x,0,.05),(.13,.2,.1),.03) for x in(-.1,.1)];box('xb3',M['black'],XB,(0,-.165,.37),(.32,.03,.07),.02);box('xb4',M['cream'],XB,(0,-.168,.49),(.27,.012,.09),.01);txt('xb5','CORS',M['ink'],XB,(0,-.177,.49),.08)
[box('xb6',M['steel'],XB,(s*.24,-.06,.26),(.1,.26,.1),.04,(0,0,s*-.5)) for s in(-1,1)];tor('xb7',M['gold'],XB,(0,0,.16),.13,.012,(.2,0,0)) if 0 else None
XM=mkmail('btnb')
def PROPS(t,d_,u,l,duck,toaster,onhead):
    on=d_ in('q3','q4','r3m');show(XG,on);show(XB,on);show(XM,False);o=0
    if not on: return
    if d_!='r3m':
        put(XB,(.82,-.3,.02*abs(math.sin(t*3))),1.45,(0,.03*math.sin(t*2),.1+.22*math.sin(t*7)*(u<.9)));T=t-LN[ID['q3']]['t0'];b=max(0,1-abs((T%1.1)-.55)/.12);x=.14+.17*ease(((T%1.1))/.55) if T%1.1<.55 else .31-.17*ease((T%1.1-.55)/.5)
        duck((x,-1.02,.05*b),1.35,.95,quack=abs(math.sin(t*12)),flap=b>0);put(XM,(x+.0,-1.24,.12),.62,(0,.1,.2));o=.0+.03*b
    else:
        o=1.25*ease((u-.05)/.25);v=max(0,u-.2);put(XB,(.86,-.22,0),1.45,(.25*ease((u-.1)/.2),0,.25));duck((.05+.75*v,-1.0,0),1.5,.95,walk=1);put(XM,(.05+.75*v,-1.22,.14),.62,(0,.1,.2))
    XA.rotation_euler=(0,o,0)
def CAM(t,d_,u,l,sh,c,g,f_):
    if d_=='q4' and t>WS('q4','and')-.06: c=V((-.45,-3.15,1.4));g=V((.24,.25,.66));f_=34
    elif sh=='two': c.x+=.1;g.x+=.11
    return c,g,f_
