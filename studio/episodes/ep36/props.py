XG=mat('xgray','#8d8f99',.8,0);XK=mat('xsky','#59b6ff',.5,.2)
XF=emp('xf',None,(.5,-.5,0));box('xf1',M['white'],XF,(0,0,.44),(.94,.07,.88),.05);XA=emp('xa',XF,(0,-.04,.55));box('xf2',XG,XA,(0,0,0),(.82,.02,.52),.012);XQ=txt('xf3','?',M['white'],XA,(0,-.013,0),.3)
XB=emp('xb',XF,(0,-.045,.55));box('xf4',XK,XB,(0,0,0),(.82,.02,.52),.012);sph('xf5',M['glow'],XB,(.26,-.012,.13),(.075,.01,.075))
for x,z,w,c in((-.2,-.12,.3,'leaf'),(.16,-.15,.36,'btng')): sph('xf6',M[c],XB,(x,-.012,z-.1),(w,.012,.2)) if 0 else None
box('xf7',M['leaf'],XB,(0,-.012,-.2),(.82,.006,.12),0);box('xf8',M['bot'],XB,(-.12,-.03,-.03),(.26,.03,.24),.03)
for s in(-1,1): box('xf9',M['black'],XB,(-.12+s*.055,-.05,.0),(.03,.012,.06),.006)
sph('xfa',M['glow'],XB,(-.12,-.03,.15),.025);cyl('xfb',M['metal'],XB,(-.12,-.03,.11),.007,.06,bev=0)
XL=[box('xl',XG,XF,(-.41+w/2,-.04,z),(w,.012,.05),.01) for w,z in((.5,.2),(.7,.11))];XT=txt('xt','My App',M['ink'],XF,(-.19,-.042,.2),.13);XU=txt('xu','Try it today',M['bot2'],XF,(-.16,-.042,.09),.085)
XC=emp('xc',None,(0,0,0));cyl('xc1',M['white'],XC,(0,0,0),.05,.16,(0,.0,0),r2=.0,bev=0);box('xc2',M['white'],XC,(0,0,-.1),(.035,.035,.1),.005)
def PROPS(t,d_,u,l,duck,toaster,onhead):
    on=d_ in('q3','q4','r3m');show(XF,on);show(XC,False)
    if not on: return
    n=d_=='r3m' and u>.22;show(XA,not n);show(XB,n);[show(e,not n) for e in XL];show(XT,n);show(XU,n)
    XF.rotation_euler=(-.07,.012*math.sin(t*2),-.14);XF.location=(.47,-.46,0);z=.95;XF.scale=(z,)*3
    if d_=='r3m':
        XF.rotation_euler=(-.07,0,-.14+6.283*ease(u/.44)*1.0);XF.scale=(z*(1+.08*math.sin(min(1,u/.5)*math.pi)),)*3
    else: XQ.rotation_euler=(1.571,.18*math.sin(t*5),0)
def CAM(t,d_,u,l,sh,c,g,f_):
    if d_=='q4' and t>WS('q4','the')-.06: c=V((-.4,-3.0,1.3));g=V((.26,.2,.66));f_=35
    elif sh=='two': c.x+=.08;g.x+=.09
    return c,g,f_
