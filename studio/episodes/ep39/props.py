XH=emp('xh',None,(.62,-.42,0));box('xh1',M['cream'],XH,(0,0,.2),(.42,.36,.4),.03);cyl('xh2',M['red'],XH,(0,0,.5),.36,.26,(0,0,.785),r2=.02,bev=.01);box('xh3',M['bot2'],XH,(-.08,-.185,.13),(.12,.02,.24),.02);XW=box('xh4',M['glow'],XH,(.1,-.185,.22),(.11,.02,.11),.015);sph('xh5',M['gold'],XH,(-.045,-.2,.12),.012)
XS=emp('xs',XH,(0,-.2,.41));box('xs1',M['btnb'],XS,(0,0,0),(.38,.02,.11),.02);txt('xs2','MY APP',M['white'],XS,(0,-.014,0),.08)
XP=[]
for k in range(13): a=k*2.4;r=.1+.022*k;XP.append(sph('xp',M['leaf'],XH,(r*1.1*math.cos(a),-.33-.05*abs(math.sin(a)),.12+.045*k),(.12,.05,.16),(0,.7*math.cos(a),0)))
XG=emp('xg',None,(0,0,0));tor('xg1',M['chr'],XG,(0,0,0),.24,.03,(1.571,0,0));cyl('xg2',M['drk'],XG,(.25,0,-.25),.035,.32,(0,-.785,0),bev=.01)
XY=emp('xy',XG,(0,.03,0))
XF=[emp('xf',None,(0,0,0)) for _ in range(12)]
for k,e in enumerate(XF): box('xf1',M[('b0','b1','b2','mug')[k%4]],e,(0,0,0),(.05,.01,.05),.004)
def PROPS(t,d_,u,l,duck,toaster,onhead):
    on=d_ in('q3','q4','r3m');show(XH,on);[show(e,False) for e in [XG]+XF]
    if not on: return
    XH.location=(.52,-.4,0);XH.scale=(1.15,)*3
    if d_!='r3m':
        T=t-LN[ID['q3']]['t0'];[setattr(e,'rotation_euler',(0,.7*math.cos(k*2.4)+.06*math.sin(t*3+k),0)) for k,e in enumerate(XP)]
        x=.42+.42*math.sin(T*1.5+2.6);z=.95+.12*math.sin(T*2.3);put(XG,(x,-1.0,z),1.0,(0,.12*math.sin(T*2),0));duck((lp_(-0.02,.12,.5+.5*math.sin(T*1.5)),-1.15,0),.5*math.sin(T*1.5),.8) if 0 else None
    else:
        for k,e in enumerate(XP): v=max(0,u-.02*k);show(e,v<.45);a=k*2.4;e.location=(.1*1.1*math.cos(a)+3*v*math.cos(a)*.6,-.33-1.2*v,.12+.045*k+2.2*v-4*v*v)
        XH.scale=(1.15*(1+.1*math.sin(min(1,u/.35)*math.pi)),)*3;put(XG,(.46,-.95,.42),1.55*pop((u-.15)/.3) if u>.15 else 0,(0,.05*math.sin(t*4),0))
        for k,e in enumerate(XF):
            v=u-.2
            if v>0: a=k*.5236;show(e,True);e.location=(.55+(.3+.9*v)*math.cos(a)*.7,-.8,.75+.9*v*math.sin(a)*.6+.6*v-1.3*v*v);e.rotation_euler=(t*7+k,t*5,k)
def CAM(t,d_,u,l,sh,c,g,f_):
    if d_=='q4' and t>WS('q4','or')-.06: c=V((-.4,-3.0,1.45));g=V((.24,.2,.66));f_=35
    elif sh=='two': c.x+=.06;g.x+=.07
    return c,g,f_
