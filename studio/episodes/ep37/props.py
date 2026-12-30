XC=emp('xc',None,(.5,-.62,0));XB=emp('xb',XC,(0,0,.4));cyl('xc1',M['red'],XB,(0,0,0),.33,.2,(1.571,0,0),bev=.04);cyl('xc2',M['white'],XB,(0,-.095,0),.27,.03,(1.571,0,0),bev=.004)
for k in range(12): a=k*.5236;box('xc3',M['ink'],XB,(.225*math.sin(a),-.113,.225*math.cos(a)),(.018,.006,.05 if k%3 else .075),0,(0,a,0))
XH=emp('xh',XB,(0,-.118,0));box('xc4',M['ink'],XH,(0,0,.06),(.035,.008,.15),.004);XN=emp('xn',XB,(0,-.126,0));box('xc5',M['bot'],XN,(0,0,.09),(.024,.008,.21),.004);sph('xc6',M['ink'],XB,(0,-.13,0),(.026,.01,.026))
for s in(-1,1): sph('xc7',M['gold'],XB,(s*.2,0,.34),(.14,.11,.1),(0,s*.55,0));cyl('xc8',M['metal'],XB,(s*.2,0,-.34),.03,.16,(0,s*-.5,0),bev=.005)
XM=emp('xm',XB,(0,0,.32));cyl('xc9',M['metal'],XM,(0,0,.06),.014,.14,bev=0);sph('xca',M['metal'],XM,(0,0,.14),(.05,.035,.035))
XW=[tor('xw',M['lamp'],None,(0,0,0),1,.022,(1.571,0,0)) for _ in range(3)]
XP=emp('xp',None,(0,0,0));sph('xp1',M['white'],XP,(0,0,0),(.36,.22,.15));sph('xp2',M['steel2'],XP,(.0,-.03,.06),(.3,.19,.11)) if 0 else None
def PROPS(t,d_,u,l,duck,toaster,onhead):
    on=d_ in('q3','q4','r4m');show(XC,on);[show(e,False) for e in XW+[XP]]
    if not on: return
    ring=d_=='q3' or (d_=='q4' and t<WS('q4','but'))
    XH.rotation_euler=(0,1.571,0);XN.rotation_euler=(0,0,0)
    if d_=='q4' and not ring: v=t-WS('q4','but');XH.rotation_euler=(0,1.571-4*v+.0,0);XN.rotation_euler=(0,-14*v,0)
    if ring:
        j=.035*math.sin(t*70);XC.location=(.5+j,-.62,.07*abs(math.sin(t*16)));XC.rotation_euler=(0,.16*math.sin(t*45),-.1);XM.rotation_euler=(0,.7*math.sin(t*80),0)
        for k,e in enumerate(XW): w=(t*1.9+k/3)%1;show(e,w<.92);r=.34+.5*w;e.location=(.5,-.6,.42);e.scale=(r,r,1.2*(1-w));e.scale=(r,r,max(.01,1-w))
    else: XC.location=(.5,-.62,0);XC.rotation_euler=(0,.03*math.sin(t*2),-.1);XM.rotation_euler=(0,0,0)
    if d_=='r4m':
        XH.rotation_euler=(0,-1.571,0);v=ease(u/.3);put(XP,(.5,-.66,.76+1.0*(1-v)),1.15,(0,.05*math.sin(t*2),0));XB.scale=(1,1,1-.06*math.sin(min(1,max(0,u-.2)/.3)*math.pi));sc_=.8
        for n_,e in enumerate(ZZ): w=(u*.6+n_/3)%1;show(e,True);e.location=V((.62+.2*w,-.8,.95+.55*w));e.scale=(.4+.8*w*(1 if w<.85 else (1-w)/.15),)*3;e.rotation_euler=(1.571,.2,0)
def CAM(t,d_,u,l,sh,c,g,f_):
    if d_=='q3': c.x+=.018*math.sin(t*47);c.z+=.014*math.sin(t*53)
    if d_=='q4' and t>WS('q4','but')-.06: c=V((-.4,-3.0,1.4));g=V((.22,.2,.62));f_=36
    elif sh=='two': c.x+=.05;g.x+=.06
    return c,g,f_
