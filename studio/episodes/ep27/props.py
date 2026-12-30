XG=mat('xg','#8fd16a',.35,.6)
XS=emp('xs',None,(0,0,0));sph('xs1',XG,XS,(0,0,.07),(.42,.13,.075));sph('xs2',XG,XS,(-.36,0,.17),(.09,.09,.16));sph('xs3',XG,XS,(-.38,0,.3),(.12,.11,.11))
XH=emp('xh',XS,(.06,0,.3));sph('xs4',M['lamp'],XH,(0,0,0),(.24,.15,.24))
for r,z in((.18,.03),(.11,.035),(.05,.045)): tor('xs5',M['crust'],XH,(0,-.1-z*.7,0),r,.024,(1.571,0,0))
XE=[]
for s in(-1,1): cyl('xs6',XG,XS,(-.38,s*.055,.44),.018,.16,(s*-.25,0,0),bev=0);e=emp('xe',XS,(-.39,s*.08,.54));sph('xs7',M['white'],e,(0,0,0),.055);sph('xs8',M['black'],e,(-.03,-.035,0),.03);XE.append(e)
sph('xs9',M['mouth'],XS,(-.46,-.065,.27),(.02,.03,.012))
XB=[mkcrate(c,x,.24,ts=.055) for c,x in(('bot','ORDERS'),('mug','ORDERS'),('b1','PHOTOS'),('b2','PHOTOS'),('b0','ORDERS'),('cream','')) ];XB.pop();
XR=emp('xr',None,(0,0,0));cyl('xr1',M['red'],XR,(0,0,0),.06,.28,(0,1.571,0),bev=.02);XF=cyl('xr2',M['flame'],XR,(.24,0,0),.07,.24,(0,1.571,0),r2=.005,bev=0)
XP=[sph('xp',M['white'],None,(0,0,0),.05,seg=14) for _ in range(8)]
def PROPS(t,d_,u,l,duck,toaster,onhead):
    on=d_ in('q3','q4','r3m');show(XS,on);[show(e,False) for e in XB+[XR]+XP]
    if not on: return
    T=t-LN[ID['q3']]['t0'];fast=d_=='r3m'
    if fast: v=max(0,u-.4);x=.56-.35*0+(.05*math.sin(t*50) if v<=0 else 0)-5.5*v*v;y=-.95
    else: x=.86-.05*T;y=-.72
    st=.06*math.sin(t*3.2);XS.location=(x,y,0);XS.scale=(1.12*(1+st),1.12,1.12*(1-st*.6));XS.rotation_euler=(0,0,.12)
    for k,e in enumerate(XE): e.rotation_euler=(.1*math.sin(t*2+k),0,0)
    if d_=='q4':
        a=WS('q4','fifty')-.35
        for k,e in enumerate(XB):
            v=(t-a-.17*k)/.25
            if v>0: v=min(1,v);put(e,(x+.07+.015*math.sin(t*4+k)*k,y,.62+.25*k*1.0+1.2*(1-ease(v))),1.0,(0,.03*math.sin(t*4)*k,(-.1,.12,-.06,.15,0)[k]))
        XH.scale=(1,1,1-.04*sum(t>a+.17*k for k in range(5)))
    else: XH.scale=(1,1,1)
    if fast:
        put(XR,(x+.08,y,.7),1.1,(0,.05*math.sin(t*40),.12));XF.scale=(1,1,1+.4*math.sin(t*70))
        for k,e in enumerate(XP): w=(u*3+k/8)%1;show(e,True);e.location=(x+.5+.55*w,y+.1*math.sin(k*2.4),.62+.2*w*math.sin(k));e.scale=(.1*math.sin(math.pi*w)+.002,)*3
def CAM(t,d_,u,l,sh,c,g,f_):
    if d_=='q4' and t>WS('q4','but')-.06: c=V((-.3,-3.3,1.25));g=V((.22,.3,.9));f_=33
    if sh=='two' and not(d_=='q4' and f_>33.5): c.x+=.12;g.x+=.13
    return c,g,f_
