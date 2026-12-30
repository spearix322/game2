def mkdrum(m,label):
    e=emp('xd',None,(0,0,0));[cyl('xd1',M[m],e,(0,0,.1+k*.19),.27,.165,bev=.025) for k in range(3)];[cyl('xd2',M['steel2'],e,(0,0,.195+k*.19),.245,.05) for k in range(2)];[sph('xd3',M['green'],e,(.17,-.215,.1+k*.19),.018) for k in range(3)];txt('xd4',label,M['white'],e,(-.03,-.28,.48),.095);return e
XD=[mkdrum('steel','DATA'),mkdrum('btng','COPY')]
XB=emp('xb',None,(0,0,0));sph('xb1',M['ink'],XB,(0,0,.17),.17);cyl('xb2',M['metal'],XB,(.07,0,.33),.05,.07,(0,.4,0));cyl('xb3',M['cream'],XB,(.12,0,.41),.012,.14,(0,.5,0),bev=0);XS=sph('xb4',M['flame'],XB,(.16,0,.48),.035);sph('xb5',M['white'],XB,(-.05,-.14,.24),(.035,.012,.045))
for s in(-1,1): sph('xb6',M['white'],XB,(s*.055,-.15,.15),(.035,.02,.045));sph('xb7',M['black'],XB,(s*.05,-.168,.15),(.016,.01,.022))
XP=[sph('xp',M['white' if k%3 else 'flame'],None,(0,0,0),.1,seg=14) for k in range(14)]
def PROPS(t,d_,u,l,duck,toaster,onhead):
    [show(e,False) for e in XD+XP+[XB]]
    if d_ in('q3','q4'):
        b=WS('q4','gone')-.12;w=t-b;T=t-LN[ID['q3']]['t0']
        if w<0:
            put(XD[0],(.55,-.4,0),1.05,(0,.025*math.sin(t*36),0));z=1+.07*math.sin(t*(8+3*T));put(XB,(lp_(1.3,.18,ease(T/.5)) if T<.5 else .18,-.98,0),1.1*z,(0,1.5*(1-ease(T/.5)),0));XS.scale=(.035*(1+.6*abs(math.sin(t*31))),)*3
        else:
            for k,e in enumerate(XP):
                a=k*2.4;v=min(1,w/1.1);r=.15+.5*ease(v*1.3);put(e,(.45+r*math.cos(a),-.6+.3*r*math.sin(a),.35+.45*math.sin(a*1.7)*r+.35*v),2.0*(1-v)**.8*(.6+.1*(k%5)) if v<1 else 0) if 0 else (show(e,v<1),setattr(e,'location',V((.45+r*math.cos(a),-.6+.3*r*math.sin(a),max(.05,.4+.6*math.sin(a*1.7)*r+.25*v)))),setattr(e,'scale',(max(.001,.36*(1-v)**.6*(.7+.1*(k%5))),)*3))
            show(NB,False)
    if d_=='r3m':
        put(XD[0],(.27,-.68,0),.8*pop(u/.25),(0,.03*math.sin(t*6),0));v=u-.3
        if v>0: put(XD[1],(.75,-.6,.5*max(0,1-v/.2)**2),.8*pop(v/.2),(0,.03*math.sin(t*6+1),0))
def CAM(t,d_,u,l,sh,c,g,f_):
    if d_=='q4' and t>WS('q4','gone')-.12:
        w=t-WS('q4','gone')+.12;k=max(0,1-w/.5);c.x+=.05*k*math.sin(t*70);c.z+=.05*k*math.sin(t*61)
    if d_=='q4' and t>WS('q4','and',1)-.06: c=V((-.5,-3.0,1.5));g=V((.16,.35,.8));f_=35
    elif sh=='two': c.x+=.06;g.x+=.07
    return c,g,f_
