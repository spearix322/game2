M.update(er=mat('er','#ff1230',em=1.7),ok=mat('ok','#12d060',em=1.5),scb=mat('scb','#14121f',.35,.5),cd1=mat('cd1','#8f9bff',em=2),cd2=mat('cd2','#ffa25e',em=2),cd3=mat('cd3','#67e0b0',em=2))
# desk monitor with three faces
XM=emp('xm',None,(0,0,0));box('xm1',M['metal'],XM,(0,0,.66),(1.06,.09,.82),.05);box('xm2',M['scb'],XM,(0,-.046,.66),(.98,.01,.74),.02);cyl('xm3',M['metal'],XM,(0,.05,.14),.05,.28);cyl('xm4',M['metal'],XM,(0,.03,.02),.22,.04)
XE=emp('xe',XM,(0,-.058,.66));txt('xe1','BUG',M['er'],XE,(0,0,.13),.33);txt('xe2','DETECTED',M['er'],XE,(0,0,-.17),.158);[box('xe3',M['er'],XE,(a*.43,0,b*.31),(.09,.008,.014),0) for a in(-1,1) for b in(-1,1)];[box('xe4',M['er'],XE,(a*.468,0,b*.275),(.014,.008,.08),0) for a in(-1,1) for b in(-1,1)]
XC=emp('xc',XM,(0,-.058,.66));XCL=[]
for k in range(9): w=(.5,.34,.62,.42,.28,.56,.38,.48,.3)[k];i0=(0,1,1,2,2,1,1,0,0)[k]*.07;XCL.append(box('xc1',M[('cd1','cd2','cd3')[k%3]],XC,(-.42+i0+w/2,0,.29-.072*k),(w,.008,.028),0))
XO=emp('xo',XM,(0,-.058,.66));txt('xo1','SUCCESS',M['ok'],XO,(0,0,-.17),.185);tk=emp('xo2',XO,(0,0,.1));box('xo3',M['ok'],tk,(-.085,0,-.03),(.18,.012,.06),.01,(0,.785,0));box('xo4',M['ok'],tk,(.07,0,.03),(.34,.012,.06),.01,(0,-.87,0))
# keyboard for the typing close-up
XK=emp('xk',None,(0,0,0));box('xk1',M['cream'],XK,(0,0,.03),(1.3,.5,.055),.025);XKK=[]
for r in range(4):
    for c in range(12): XKK.append(box('xk2',M['white'] if (r,c)!=(1,11) else M['bot'],XK,(-.56+.102*c,.17-.112*r,.075),(.084,.092,.035),.012,seg=2))
# floppy disk
XD=emp('xd',None,(0,0,0));box('xd1',M['btnb'],XD,(0,0,0),(.46,.05,.46),.03);box('xd2',M['chr'],XD,(.02,-.028,.15),(.26,.02,.15),.008);box('xd3',M['ink'],XD,(.08,-.04,.15),(.05,.01,.1),.003);box('xd4',M['white'],XD,(0,-.028,-.09),(.34,.015,.22),.01);[box('xd5',M['steel2'],XD,(0,-.038,-.04-.05*k),(.26,.005,.014),0) for k in range(3)]
XA=emp('xa',None,(0,0,0));box('xa1',M['gold'],XA,(.1,0,0),(.2,.05,.07),.01);[box('xa2',M['gold'],XA,(.045,0,s*.055),(.2,.05,.07),.01,(0,-s*.785,0)) for s in(-1,1)]
XF=[emp('xf',None,(0,0,0)) for _ in range(26)]
for k,e in enumerate(XF): box('xf1',M[('b0','b1','b2','btnb','pink')[k%5]],e,(0,0,0),(.06,.01,.045),.004)
MUGS=[o for o in bpy.data.objects if o.name.split('.')[0] in('mug','mh')]
def setarm(s,g,out=.2,curl=.1,fwd=None,up=-.18):
    sho=V((.12,1.55,0))+V((s*.55,0,.42));mid=(sho+g)/2+V((s*out,.05,up));ua,fa,el,so,(H,fs,th),cu=arm[s];setlimb(ua,sho,mid);setlimb(fa,mid,g);el.location=mid;so.location=sho;d=(fwd or (g-mid)).normalized();H.location=g;H.rotation_quaternion=d.to_track_quat('Z','Y');cu.location=g
    for n,fg in enumerate(fs): c=curl[n] if isinstance(curl,tuple) else curl;fg.rotation_euler=(1.7*c,(n-1.5)*.13*(1-min(1,c)),0)
HIT=9.5
def PROPS(t,d_,u,l,duck,toaster,onhead):
    for s in(-1,1): arm[s][4][1][1].scale=(1,)*3
    ba[-1].scale=(1.9,1.15,1.15) if d_=='y1' else (1,)*3
    for o in MUGS: o.hide_render=d_ in('q2','q3','y1')
    [show(e,False) for e in [XM,XK,XD,XA]+XF]
    if d_ in('q1','q2'): BT.location=(-.38,-.45,-9);show(PL,False)
    if d_ in('q2','q3','y1'):
        put(XM,(.68 if d_=='y1' else .58,-.1,0),1.12*(1+.05*math.exp(-u*7)*math.sin(u*30)) if d_=='q2' else 1.12,(0,0,-.2));show(XE,d_=='q2' and (u>.5 or int(t*12)%2==0));show(XC,d_=='q3');show(XO,d_=='y1')
        if d_=='q2':
            j=.012*math.sin(t*55)*math.exp(-((t*2)%1)*4);XE.location=(j,-.058,.66)
            k=.05*abs(math.sin(t*math.pi*2));setarm(1,V((.74,.12,1.5+k)),.3,(1.2,0,1.2,1.2),V((-.1,-.55,-1)));arm[1][4][1][1].scale=(1.2,1.2,1.7)
        if d_=='q3': [show(b,True) for b in XCL]
    if d_=='q3':
        v=min(1,u/.42);a=arc((.45,-.35,.55),(-.38,-.45,0),v,.75);BT.location=a;k=max(.05,.25+.75*ease(v));sq=1-.22*math.sin(min(1,max(0,(u-.42)/.22))*math.pi);BT.scale=(k/math.sqrt(sq),k/math.sqrt(sq),k*sq);BT.rotation_euler=(0,6.283*(1-ease(v)),0);show(PL,u>.5);PL.scale=(max(.01,pop((u-.5)/.2)),)*3
        ba[-1].rotation_euler=(0,1.05+.45*math.sin(t*4*math.pi),0);ba[1].rotation_euler=(0,-.2,0)
    else: PL.scale=(1,)*3
    PL.location=(-.38,-1.0,0)
    if d_=='r1':
        show(PL,False);BT.location=(-.62,.62,0);BT.scale=(.62,)*3;BT.rotation_euler=(0,0,.35);put(XK,(.12,.05,0),1,(0,0,0));n=int(u*14)
        for k,o in enumerate(XKK): o.location.z=.075
        for s in(-1,1):
            f=u*14/2+(.5 if s>0 else 0);ph=f%1;hit=max(0,1-abs(ph-.5)/.3);r=int(f)*7+(3 if s>0 else 0);x=s*(.16+.07*(r%4));y=.06-.07*(r%3)
            if u>1.25 and s>0: x,y=.42,.0;hit=max(0,1-abs(u-1.5)/.12)
            g=V((.12+x,.3+y,.25-.07*hit));setarm(s,g,.28,tuple(.42+.3*hit*(q==(r%4))+.06*q for q in range(4)),V((-s*.12,-1,-.35)))
            kx=min(range(48),key=lambda q:(XKK[q].location.x-x)**2+(XKK[q].location.y-(y-.02))**2);XKK[kx].location.z=.075-.022*hit
    if d_=='y1':
        v=t-HIT;h=max(0,1-abs(v)/.3);h=ease(h);j=max([0]+[1-abs(t-(HIT+1+.5*k))/.2 for k in range(4)])
        BT.location=(-.24,-.45,.42*h+.16*ease(j));PL.location=(-.24,-1.0,0);BT.rotation_euler=(0,0,0);ba[-1].rotation_euler=(0,1.15 if v<.35 else .9+.4*math.sin(t*12),0);ba[1].rotation_euler=(0,-1.0-.4*math.sin(t*12+1),0)
        bpy.context.view_layer.update();tip=ba[-1].matrix_world@V((-.26,0,.02))
        if v<.4: k=ease((t-9)/.42) if v<0 else 1-ease((v-.1)/.3);R=V((-.55,1.0,1.2));setarm(-1,R.lerp(tip+V((-.03,.14,-.02)),k),.25,0,V((.1,-.45,1)))
        for n,e in enumerate(XF):
            if v>0 and v<2.4:
                a=n*2.399;sp=.9+.5*((n*7)%5)/5;e.location=tip+V((sp*math.cos(a)*.75*min(v,1.2),-.25*min(v,1)-.1,sp*abs(math.sin(a))*1.5*v+.35*v-1.15*v*v));show(e,e.location.z>.02);e.rotation_euler=(t*6+n,t*5,n)
    if d_=='y3':
        show(PL,False);b=abs(math.sin(t*2*math.pi))
        setarm(-1,V((-.62,.72,1.36+.03*b)),.14,(1.25,0,1.25,1.25),V((0,-.12,1)),-.3);arm[-1][4][1][1].scale=(1.25,1.25,1.9)
        if u>.25: put(XD,(.86,.55,1.62+.04*b),1.0*pop((u-.25)/.25),(0,.06*math.sin(t*3),-.15))
        if u>.5: put(XA,(.5+.04*b,.2,1.25),0)
        BT.location=(-.4,-.45,-9)
def CAM(t,d_,u,l,sh,c,g,f_):
    if d_=='q2': z=ease(u/.35);c=V((-.25+.1*u,-3.3+.35*z,1.3));g=V((.28,.5,.95));f_=33
    if d_=='q3': c=V((-.1-.1*u,-3.65+.2*u,1.25));g=V((.12,.6,.78));f_=33
    if d_=='r1': z=ease(u/1.9);c=V((.95-.3*z,-1.55+.15*z,1.15));g=V((.08,.28,.24));f_=36
    if d_=='y1': c=V((-.55+.2*u,-3.85+.15*u,1.35));g=V((.1,.5,.86));f_=33
    if d_=='y3': c=V((.35-.08*u,-3.2+.1*u,1.25));g=V((.14,1.0,1.28));f_=36
    return c,g,f_
