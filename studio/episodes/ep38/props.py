XG=emp('xg',None,(.62,-.46,0));XG.scale=(.9,)*3;XB=emp('xb',XG,(0,0,0));sph('xg1',M['pink'],XB,(0,0,.36),(.4,.29,.29));sph('xg2',M['pink'],XB,(-.33,-.06,.4),(.2,.19,.19));cyl('xg3',M['nose'],XB,(-.53,-.09,.38),.085,.08,(0,1.571,.2),bev=.02)
for s in(-1,1):
    sph('xg4',M['mouth'],XB,(-.575,-.1+s*.03,.38),(.012,.014,.022));sph('xg5',M['pink'],XB,(-.3,-.05+s*.13,.6),(.05,.035,.09),(s*-.3,.3,0))
for x in(-.2,.2):
    for y in(-.13,.13): cyl('xg6',M['nose'],XB,(x,y,.07),.06,.16,bev=.02)
sph('xg7',M['black'],XB,(-.38,-.24,.46),(.028,.018,.036));sph('xg7',M['white'],XB,(-.385,-.256,.472),.01);box('xg8',M['slot'],XB,(0,0,.65),(.2,.03,.02),.004);tor('xg9',M['nose'],XB,(.42,0,.4),.05,.016,(1.571,0,.3))
def coin(n):
    e=emp(n,None,(0,0,0));cyl('xc1',M['gold'],e,(0,0,0),.12,.032,(1.571,0,0));txt('xc2','1¢',M['crust'],e,(0,-.019,0),.12);return e
XC=[coin('xc') for _ in range(6)];XE=coin('xe')
for s in(-1,1): sph('xe1',M['white'],XE,(s*.04,-.03,.05),(.026,.012,.03));sph('xe2',M['black'],XE,(s*.038,-.041,.05),(.012,.006,.015));cyl('xe3',M['crust'],XE,(s*.045,0,-.15),.013,.09,(0,s*.12,0),bev=0)
def PROPS(t,d_,u,l,duck,toaster,onhead):
    on=d_ in('q3','q4','r3m');show(XG,on);[show(e,False) for e in XC+[XE]]
    if not on: return
    XG.rotation_euler=(0,0,.22);k_=0
    if d_=='q3': 
        v=max(0,u-.05);x=.62-.62*v;put(XE,(x,-1.0,.21+.05*abs(math.sin(t*13))),1.35,(0,-.12+.12*math.sin(t*13),.1));k_=.04*math.sin(t*20)
    if d_=='q4':
        a=WS('q4','so')-.1
        for k,e in enumerate(XC):
            v=(t-a-.27*k)/.42
            if 0<v<1: put(e,arc((.35+.1*(k%3),-.6,1.75),(.62,-.46,.56),v,.0),.95,(0,.5*math.sin(v*4),v*6))
            k_=max(k_ if isinstance(k_,float) else 0,1-abs(v-1.1)/.2)
        XB.scale=(1+.05*k_,1+.05*k_,1-.07*k_)
        w=t-LN[ID['q4']]['t0'];put(XE,(.12+.03*math.sin(t*2),-1.05,.21+.02*abs(math.sin(t*6))),1.15,(0,.1*math.sin(t*6),.2))
    if d_=='r3m':
        v=max(0,u-.1);x=-.35+1.0*ease(v/.6);h=.55*math.sin(math.pi*min(1,max(0,(v-.6)/.5)));put(XE,(lp_(.05,.42,ease(v/.55)),-1.02,.21+.05*abs(math.sin(t*13))*(v<.55)+.2*abs(math.sin(max(0,v-.55)*8))),1.45,(0,.15*math.sin(t*10),0));XB.scale=(1,1,1+.05*abs(math.sin(t*8)))
    elif d_=='q3': XB.scale=(1,1,1)
def CAM(t,d_,u,l,sh,c,g,f_):
    if d_=='q4' and t>WS('q4','and')-.06: c=V((-.45,-3.1,1.55));g=V((.24,.25,.66));f_=35
    elif sh=='two': c.x+=.08;g.x+=.09
    return c,g,f_
