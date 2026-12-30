XL=emp('xl',None,(.52,-.45,0));box('xl1',M['chr'],XL,(0,0,.03),(.8,.52,.05),.02);box('xl2',M['ink'],XL,(0,.04,.058),(.68,.26,.006),.002);XS=emp('xs',XL,(0,.25,.05));XS.rotation_euler=(-.25,0,0);box('xl3',M['chr'],XS,(0,0,.27),(.8,.035,.54),.02);box('xl4',M['green'],XS,(0,-.02,.27),(.72,.008,.46),.004);txt('xl5','IT WORKS',M['ink'],XS,(0,-.028,.27),.14)
XK=emp('xk',None,(0,0,0));tor('xk1',M['gold'],XK,(-.2,0,0),.09,.03,(1.571,0,0));cyl('xk2',M['gold'],XK,(.08,0,0),.028,.4,(0,1.571,0),bev=.004)
for x in(.17,.25): box('xk3',M['gold'],XK,(x,0,-.06),(.04,.036,.1),.005)
XF=[sph('xf',M['white'],None,(0,0,0),.05,seg=14) for _ in range(10)]
def PROPS(t,d_,u,l,duck,toaster,onhead):
    [show(e,False) for e in XF+[XK]];show(XL,d_=='q4');fly=d_ in('q3','r3m');show(RK,fly);h=0;x=.55;rot=0;s=1.35
    if d_=='q3':
        v=u-.15;h=2.6*v*v if v<.55 else .79+1.5*(v-.55)-5.5*(v-.55)**2;h=max(0,h) if v>0 else 0;dn=v>.95;rot=2.9*ease((v-.6)/.35);x=.55-.2*max(0,min(1,v-.5));land=v>.6 and h<=0
        if land: rot=1.75;RF.hide_render=True
        RK.location=(x,-.6,h+(.16 if land else 0));RK.rotation_euler=(0,rot,0);RF.hide_render=v>.6
    if d_=='r3m':
        v=max(0,u-.1);h=.55*v*v+.15*v;h=min(h,.55+.15*math.sin(t*5)) if v<9 else h;RK.location=(.5+.32*math.sin(v*3.2),-.6,h);RK.rotation_euler=(0,.35*math.cos(v*3.2),0);RF.hide_render=False
        put(XK,(.5+.32*math.sin(v*3.2),-.86,h+.26),.55,(0,.35*math.cos(v*3.2),0))
    RK.scale=(s,)*3;RF.scale=(1,1,1+.35*math.sin(t*60))
    if fly:
        for k,e in enumerate(XF):
            w=(u*1.6+k/10)%1;show(e,True);a=k*2.4;e.location=(.55+(.1+.5*w)*math.cos(a)*.7,-.6+(.1+.4*w)*math.sin(a)*.6,.04+.1*w);e.scale=(.09*math.sin(math.pi*w)+.002,)*3
    if d_=='q4':
        XL.rotation_euler=(0,0,-.18);a=WS('q4','keys')-.25;v=(t-a)/.3
        if v>0: b=WS('q4','stayed')-.1;w=max(0,t-b);put(XK,(.5,-.72,.52+.03*math.sin(t*4)-.36*ease(w/.25)),1.1*pop(v),(0,.25*math.sin(t*3)*(w<=0),0))
def CAM(t,d_,u,l,sh,c,g,f_):
    if d_=='q4' and t>WS('q4','and')-.06: c=V((-.5,-3.0,1.55));g=V((.2,.2,.6));f_=36
    return c,g,f_
