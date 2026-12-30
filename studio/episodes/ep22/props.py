XC=[mkcrate(c,s,.3,ts=.07) for c,s in(('b0','MON'),('b1','TUE'),('b2','WED'),('mug','THU'),('bot','FRI'))]
XP=[(.36,-.5,0),(.7,-.5,0),(.4,-.5,.3),(.7,-.48,.3),(.55,-.5,.6)]
XR=emp('xr',None,(.02,-.95,0));cyl('xr1',M['cream'],XR,(0,0,.05),.2,.1,bev=.02);XB=cyl('xr2',M['btnb'],XR,(0,0,.13),.16,.09,bev=.03);tor('xr3',M['white'],XB,(0,0,.05),.075,.016);cyl('xr4',M['white'],XB,(.075,0,.052),.04,.02,(0,0,.5),r2=.002,bev=0)
XF=[[sph('xf',M['white'],None,(0,0,0),.03,seg=12) for _ in range(6)] for _ in XC]
XS=emp('xs',None,(.55,-.42,0));box('xs1',M['steel'],XS,(0,0,.36),(.72,.56,.72),.05);box('xs2',M['slot'],XS,(0,-.27,.36),(.58,.03,.58),.01);XD=emp('xd',XS,(-.3,-.29,.36));box('xs3',M['steel2'],XD,(.3,0,0),(.6,.06,.6),.03);tor('xs4',M['gold'],XD,(.34,-.05,0),.1,.022,(1.571,0,0));sph('xs5',M['gold'],XD,(.34,-.05,0),.035)
for a in(0,1.571): cyl('xs6',M['gold'],XD,(.34,-.05,0),.014,.2,(0,a,0),bev=0)
def PROPS(t,d_,u,l,duck,toaster,onhead):
    on=d_ in('q3','q4');show(XR,on);show(XS,d_=='r3m')
    for r in XF:
        for e in r: show(e,False)
    p=WS('q4','refresh')-.02;XB.location.z=.13-.05*max(0,1-abs(t-p-.06)/.12)
    for k,e in enumerate(XC):
        show(e,on or d_=='r3m')
        if on:
            t0=WS('q4','wipes')+.13*(4-k);v=(t-t0)/.16;put(e,XP[k],1 if v<0 else max(0,1+.3*math.sin(min(1,v)*3)-1.3*min(1,v)),(0,.03*math.sin(t*6+k)*(k>1),(-.1,.08,.05,-.06,.1)[k]));e.location.z+=0
            if 0<v<2.6:
                for j,q in enumerate(XF[k]): a=j*1.047;w=v/2.6;show(q,True);q.location=V(XP[k])+V((math.cos(a)*(.1+.25*w),-.2,.15+math.sin(a)*(.1+.25*w)));q.scale=(.045*(1-w)+.002,)*3
        elif d_=='r3m':
            t0=l['t0']+.1+.13*k;v=(t-t0)/.35;put(e,arc((-.05-.1*k,-1.0,.0),(.55,-.62,.25),v,.75),max(0,.8*(1-max(0,v-.6)/.4)) if v<1 else 0,(0,v*3,0))
    XD.rotation_euler=(0,0,-1.9*(1-ease((u-1.05)/.25)));XS.rotation_euler=(0,0,-.16)
def CAM(t,d_,u,l,sh,c,g,f_):
    if d_=='q4' and t>WS('q4','and')-.06: c=V((-.55,-3.1,1.7));g=V((.16,.3,.72));f_=34
    return c,g,f_
