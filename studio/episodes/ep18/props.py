YB=emp('yb',None,(.5,-.55,0));box('yb1',M['cream'],YB,(0,0,.07),(.62,.56,.14),.05);YC=cyl('yb2',M['red'],YB,(0,0,.17),.21,.16,bev=.04);YT=txt('yb3','YES',M['ink'],YB,(0,-.285,.07),.13);YU=txt('yb4','YES',M['white'],YC,(0,-.01,.083),.19,(0,0,0))
GL=emp('gl',YB,(0,0,0));CG=mat('cage','#cfe6ff',.05,1);
for a in range(8): cyl('gl1',M['chr'],GL,(.29*math.cos(a*.785),.27*math.sin(a*.785),.33),.013,.42,bev=0)
tor('gl2',M['chr'],GL,(0,0,.53),.28,.02);sph('gl3',M['gold'],GL,(0,0,.56),.04);box('gl4',M['red'],GL,(0,-.3,.36),(.34,.03,.17),.02);txt('gl5','DENY',M['white'],GL,(0,-.318,.36),.11)
CT=emp('ct',None,(.5,-.3,.5));box('ct1',M['ink'],CT,(0,0,0),(.42,.06,.26),.04);CTT=txt('ct2','90',M['green'],CT,(0,-.035,0),.2)
def PROPS(t,d_,u,l,duck,toaster,onhead):
    on=d_ in('q3','q5','q6','r3m')
    for e in(YB,CT,GL): show(e,False)
    if not on: return
    show(YB,True);show(GL,d_=='r3m');yb=[w[1] for w in LN[ID['q3']]['words']]+[LN[ID['q5']]['words'][0][1]]
    k=max([1-abs(t-a-.08)/.13 for a in yb]+[0]);YC.location.z=.17-.075*k;YC.scale=(1+.06*k,1+.06*k,1)
    if d_ in('q3','q5'):
        n=90+sum(t>a+.06 for a in yb)-(1 if d_=='q3' else 0);s=str(min(93,n));show(CT,True);CT.location=(.74,-.05,1.0);z=1+.35*max([math.exp(-(t-a-.06)*9) for a in yb if t>a+.06]+[0]);CT.scale=(1.25*z,)*3;CT.rotation_euler=(0,0,-.1)
        if CTT.data.body!=s: CTT.data.body=s
    if d_=='r3m':
        v=ease(u/.22);GL.location=(0,0,1.0*(1-v));j=abs(math.sin(max(0,u-.3)*9))*(u>.3);YB.rotation_euler=(0,0,.05*j*math.sin(u*40))
    else: YB.rotation_euler=(0,0,0)
def CAM(t,d_,u,l,sh,c,g,f_):
    if d_=='q5' and t>WS('q5','no')-.08: c=V((.1,-2.5,1.3));g=V((.12,1.2,1.1));f_=33
    if d_=='q6': c=V((.95-.2*u/2,-3.0,1.5));g=V((.02,.2,.72));f_=33
    if d_=='q6' and t>WS('q6','scary')-.3: c=V((-.75,-3.0,.75));g=V((.0,.5,.8));f_=36
    if d_=='r3m': g.z-=.06
    return c,g,f_
