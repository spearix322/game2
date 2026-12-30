XB=emp('xb',None,(.5,-.5,0));cyl('xb1',M['steel2'],XB,(0,0,.27),.25,.54,r2=.31,bev=.02);tor('xb2',M['steel'],XB,(0,0,.54),.31,.025);cyl('xb3',M['slot'],XB,(0,0,.535),.29,.01,bev=0);box('xb4',M['red'],XB,(0,-.29,.3),(.4,.03,.17),.02,(.1,0,0));txt('xb5','SPAM',M['white'],XB,(0,-.312,.3),.12)
XM=[mkmail() for _ in range(9)]
XG=mkmail('btng');XC=emp('xc',XG,(.0,-.03,.12));cyl('xc1',M['btng'],XC,(0,0,0),.085,.02,(1.571,0,0),bev=.004)
for a,l_,x,z in((.75,.05,-.03,-.012),(-.7,.1,.018,.008)): box('xc2',M['white'],XC,(x,-.014,z),(.018,.008,l_),0,(0,a if a<0 else -.75,0)) if 0 else box('xc2',M['white'],XC,(x,-.014,z),(l_,.008,.02),0,(0,-a if a<0 and 0 else a if a>0 else a,0))
def PROPS(t,d_,u,l,duck,toaster,onhead):
    on=d_ in('q3','q4');show(XB,on);[show(e,False) for e in XM+[XG]]
    if on:
        T=t-LN[ID['q3']]['t0'];hit=0
        for k,e in enumerate(XM):
            v=(T-.1-.3*k)/.55
            if v<=0: continue
            s=-1 if k%2 else 1
            if v<1: show(e,True);e.location=arc((.5+s*.75,-.75,.75+.1*(k%3)),(.5,-.5,.42),v,.75);e.scale=(1.05*(1-.25*v),)*3;e.rotation_euler=(.4*v,s*3.5*v,.3*s)
            elif k>4: hit=1;show(e,True);e.location=((.5+(.1,-.1,.02,.14)[k-5]),-.5-.04*(k%2),.42+.03*(k-5));e.scale=(.85,)*3;e.rotation_euler=(.1,(.5,-.6,.2,-.35)[k-5],.2)
            hit=max(hit if hit!=1 else 0,1-abs(v-1.08)/.12)
        XB.scale=(1+.05*max(0,hit),1+.05*max(0,hit),1-.08*max(0,hit));XB.rotation_euler=(0,.02*math.sin(t*30)*max(0,hit),0)
    if d_=='r4m':
        v=pop(u/.3);put(XG,(.48,-.7,.2+.03*math.sin(t*4)),1.9*v,(0,.06*math.sin(t*3),-.12));a=.5;z=1+2.2*(1-ease((u-a)/.12)) if u>a else .001;XC.scale=(z*1.15,)*3;show(XC,u>a)
def CAM(t,d_,u,l,sh,c,g,f_):
    if d_=='q4' and t>WS('q4','and')-.06: c=V((-.5,-3.1,1.75));g=V((.18,.3,.7));f_=34
    return c,g,f_
