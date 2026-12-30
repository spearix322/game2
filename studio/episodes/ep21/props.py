CHX=emp('chx',None,(.52,-.5,0));box('cx1',M['mug'],CHX,(0,0,.2),(.6,.46,.4),.04);box('cx2',M['gold'],CHX,(0,0,.43),(.64,.5,.1),.04);box('cx3',M['gold'],CHX,(0,-.235,.3),(.17,.05,.2),.03);cyl('cx4',M['ink'],CHX,(0,-.262,.31),.028,.02,(1.571,0,0),bev=0);txt('cx5','PRO',M['white'],CHX,(-.19,-.24,.13),.1)
CO=[emp('co',None,(0,0,0)) for _ in range(7)]
for e in CO: cyl('co1',M['gold'],e,(0,0,0),.085,.03,(1.571,0,0),bev=.01);cyl('co2',M['lamp'],e,(0,-.012,0),.055,.022,(1.571,0,0),bev=0)
BLR=emp('bl',None,(.52,-.6,0));cyl('bl0',M['ink'],BLR,(0,0,.03),.34,.06,bev=.02);BLD=emp('bd',BLR,(0,0,.07))
sph('bl1',M['gold'],BLD,(0,0,.03),(.29,.29,.27));cyl('bl2',M['gold'],BLD,(0,0,.02),.31,.04,bev=.01);cyl('bl3',M['chr'],BLD,(0,0,.32),.03,.08,bev=0);BLT=sph('bl4',M['red'],BLD,(0,0,.38),.065)
WV=[tor('wv',M['lamp'],BLR,(0,0,.5),1,.012) for _ in range(3)]
def PROPS(t,d_,u,l,duck,toaster,onhead):
    show(CHX,d_ in('q3','q4'));show(BLR,d_=='r2m')
    for e in CO+WV: show(e,False)
    if d_ in('q3','q4'):
        T=t-LN[ID['q3']]['t0'];hit=0
        for k,e in enumerate(CO):
            a=T-.12-.24*k
            if a<0: continue
            fall=.3;s=-1 if k%2 else 1
            if a<fall: p=V((.52+.05*s,-.55,1.9-1.42*(a/fall)**2+.08))
            else:
                b=min(1,(a-fall)/.5);hit=max(hit,1-(a-fall)/.12) if a-fall<.12 else hit
                e_=V((.52+s*(.5 if s>0 else .32)-.05*(k%3),-.86-.12*(k//2),.09));p=V((.52+.05*s,-.55,.56)).lerp(e_,b)+V((0,0,.45*math.sin(math.pi*b)))
            show(e,True);e.location=p;r=min(a,.8);e.rotation_euler=(0,r*9*s,.2*s)
        CHX.scale=(1+.05*hit,1+.05*hit,1-.12*hit);CHX.rotation_euler=(0,0,-.08)
    if d_=='r2m':
        h=[.12,.62];k=max([math.exp(-(t-l['t0']-a)*3.5) for a in h if u>a]+[0]);BLD.rotation_euler=(.05*k*math.sin(t*60),.14*k*math.sin(t*52),0);BLR.scale=(1.05,)*3
        for j,w in enumerate(WV):
            q=u-.12-.28*j
            if 0<q<.6: show(w,True);w.scale=(.2+.42*q,.2+.42*q,1);w.location=(0,0,.5+.25*q)
def CAM(t,d_,u,l,sh,c,g,f_):
    if d_=='q4' and t>WS('q4','so')-.06: c=V((-.55,-3.1,1.7));g=V((.16,.3,.7));f_=34
    return c,g,f_
