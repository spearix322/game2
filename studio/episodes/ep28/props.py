XC=mat('xc','#d9a066',.8,0);XH=mat('xh','#ffc94a',.4,.4)
XP=[]
for k in range(5): e=emp('xp',None,(0,0,0));box('xp1',XC,e,(0,0,.055),(.6,.6,.11),.012);box('xp2',M['red'],e,(0,-.303,.055),(.3,.004,.06),0);txt('xp3','PIZZA',M['white'],e,(0,-.307,.055),.055);cyl('xp4',M['red'],e,(0,0,.112),.17,.006,bev=0);txt('xp5','P',M['white'],e,(0,0,.117),.2,(0,0,0));XP.append(e)
XZ=emp('xz',None,(0,0,0));cyl('xz1',M['crust'],XZ,(0,0,.03),.34,.05,bev=.02);cyl('xz2',XH,XZ,(0,0,.055),.3,.03,bev=.01)
for k in range(8): a=k*.785+.3;r=.19 if k%2 else .1;cyl('xz3',M['red'],XZ,(r*math.cos(a)*1.1,r*math.sin(a)*1.1,.075),.05,.012,bev=.004)
for k in range(9): a=k*2.4;sph('xz4',M['leaf'],XZ,(.24*math.cos(a)*(.4+.07*k),.24*math.sin(a)*(.4+.07*k),.078),(.022,.012,.008),(0,0,a))
XB=emp('xb',None,(0,-.98,0));box('xb1',M['cream'],XB,(0,0,.05),(.36,.3,.1),.04);XK=cyl('xb2',M['btng'],XB,(0,0,.11),.11,.09,bev=.03)
def PROPS(t,d_,u,l,duck,toaster,onhead):
    on=d_ in('q3','q4');[show(e,False) for e in XP+[XZ]];show(XB,d_=='q4')
    if on:
        T=t-LN[ID['q3']]['t0']
        for k,e in enumerate(XP):
            v=(T-.05-.2*k)/.24
            if v>0: v=min(1,v);z=.115*k;q=1-.25*max(0,1-abs(T-.05-.2*k-.27)/.07);put(e,(.56+(.0,.03,-.03,.02,-.01)[k]+.012*k*math.sin(t*3)*(k>2),-.5,z+1.3*(1-v*v)),1.02,(0,0,(-.1,.06,-.2,.12,-.05)[k]));e.scale=(1.02,1.02,1.02*q)
        XB.location=(.12,-1.0,0);a=WS('q4','clicked');k_=max([1-abs(t-a-.17*j-.06)/.07 for j in range(9)]+[0]);XK.location.z=.11-.05*k_
    if d_=='r3m':
        v=pop((u-.05)/.3) if u>.05 else 0;put(XZ,(.47,-.62,.28+.03*math.sin(t*4)),1.25*v,(.75,0,t*1.3))
def CAM(t,d_,u,l,sh,c,g,f_):
    if d_=='q4' and t>WS('q4','and')-.06: c=V((-.5,-3.1,1.7));g=V((.18,.3,.7));f_=34
    return c,g,f_
