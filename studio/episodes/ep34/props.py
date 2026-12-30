XH=emp('xh',None,(.5,-.5,0));box('xh1',M['ink'],XH,(0,0,.52),(.56,.07,1.04),.07);box('xh2',M['white'],XH,(0,-.034,.52),(.5,.01,.94),.03);box('xh3',M['ink'],XH,(0,-.04,.94),(.14,.008,.035),.012)
XE=[]
for c,w,h,z,s in(('mug',.44,.1,.84,'MENU'),('b0',.44,.24,.63,'PHOTO'),('cream',.44,.12,.42,'TEXT'),('btng',.34,.13,.2,'BUY')): e=emp('xe',XH,(0,-.05,z));box('xe1',M[c],e,(0,0,0),(w,.03,h),.014);txt('xe2',s,M['ink' if c in('b0','cream') else 'white'],e,(0,-.02,0),.08);XE.append(e)
ZZ_=(.84,.63,.42,.2);BAD=((-.05,.72,.12),(.14,.6,-.18),(-.1,.5,.3),(0,.2,0))
def PROPS(t,d_,u,l,duck,toaster,onhead):
    on=d_ in('q3','q4','r3m');show(XH,on)
    if not on: return
    XH.rotation_euler=(-.1,.015*math.sin(t*2),-.14);XH.location=(.47,-.5,0)
    for k,e in enumerate(XE):
        g=V((0,-.05,ZZ_[k]));b=V((BAD[k][0],-.05-.035*k,BAD[k][1]));r=BAD[k][2]
        if d_=='r3m': v=pop((u-.08*k)/.3) if u>.08*k else 0;e.location=b.lerp(g,v);e.rotation_euler=(0,r*(1-v),0);z=1+.12*max(0,1-abs(u-.95)/.12)*(k==3);e.scale=(z,)*3
        else:
            T=t-LN[ID['q3']]['t0'];e.scale=(1,)*3;e.location=b;e.rotation_euler=(0,r+.03*math.sin(t*4+k),0)
            if k==3: w=max(0,T-.35);x=.34*ease(w/.4);f=max(0,w-.4);e.location=(x,-.12-.35*min(1,f/.45),max(-.02,.2-2.2*f*f));e.rotation_euler=(-1.45*min(1,f/.42),.5*ease(w/.4),0)
def CAM(t,d_,u,l,sh,c,g,f_):
    if d_=='q4' and t>WS('q4','but')-.06: c=V((-.4,-3.0,1.4));g=V((.26,.2,.62));f_=36
    elif sh=='two': c.x+=.08;g.x+=.09
    return c,g,f_
