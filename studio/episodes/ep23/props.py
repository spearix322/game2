XC=emp('xc',None,(.55,-.6,0));box('xc1',M['red'],XC,(0,0,.2),(.92,.44,.2),.08);box('xc2',M['red'],XC,(.04,0,.36),(.5,.38,.22),.08);box('xc3',M['steel2'],XC,(.04,-.186,.37),(.4,.02,.12),.02);box('xc3',M['steel2'],XC,(-.2,0,.37),(.03,.3,.12),.01);box('xc9',M['red'],XC,(.04,-.19,.37),(.03,.02,.13),0)
XW=[]
for x in(-.28,.29):
    for y in(-.2,.2): e=emp('xw',XC,(x,y,.1));cyl('xw1',M['ink'],e,(0,0,0),.105,.08,(1.571,0,0),bev=.02);cyl('xw2',M['chr'],e,(0,-.035 if y<0 else .035,0),.05,.03,(1.571,0,0),bev=.005);box('xw3',M['ink'],e,(0,-.052,0),(.07,.006,.014),0);XW.append(e)
for y in(-.13,.13): sph('xc4',M['bulb'],XC,(-.455,y,.22),(.02,.045,.04))
XT=emp('xt',XC,(.04,-.1,.62));box('xt1',M['lamp'],XT,(0,0,0),(.5,.04,.3),.03);txt('xt2','$1',M['ink'],XT,(0,-.026,0),.24)
XM=[cyl('xm',M['white'],None,(0,0,0),.05,.02,bev=0) for _ in range(5)]
def PROPS(t,d_,u,l,duck,toaster,onhead):
    show(XC,d_ in('q3','q4','r3m'));[show(e,False) for e in XM];rl=0
    if d_=='q3':
        v=min(1,u/.55);x=lp_(2.2,.58,ease(v));XC.location=(x,-.62,.012*abs(math.sin(t*20)));XC.rotation_euler=(0,-.12*math.sin(min(1,max(0,(u-.5)/.35))*3.14),.12);rl=-x*9
    if d_=='q4': XC.location=(.58,-.62,.008*abs(math.sin(t*20)));XC.rotation_euler=(0,.05*math.sin(t*5)*(t>WS('q4','agreed',0)-.2),.12)
    if d_=='r3m':
        x=.35+.75*max(0,u-.35)**1.7;XC.location=(x,-.75-.1*u,.02*abs(math.sin(t*22)));XC.rotation_euler=(0,.06,3.0);rl=x*9;duck((x-.02,-.75-.1*u,.42),1.4,.62,quack=abs(math.sin(t*12)),flap=1)
        for k,e in enumerate(XM):
            v=(u*2.2+k/5)%1;show(e,True);e.location=(x-.45-.35*v,-.75,.1+.25*v);e.scale=(.4+1.2*v*(1-v)*2,)*3
    for e in XW: e.rotation_euler=(0,rl,0)
    XT.rotation_euler=(0,.12*math.sin(t*5),0);z=1+.5*math.exp(-max(0,t-WS('q4','agreed'))*7)*(d_=='q4' and t>WS('q4','agreed'));XT.scale=(z,)*3;show(XT,d_ in('q3','q4'))
def CAM(t,d_,u,l,sh,c,g,f_):
    if d_=='q4' and t>WS('q4','and')-.06: c=V((-.55,-3.1,1.6));g=V((.18,.3,.66));f_=34
    return c,g,f_
