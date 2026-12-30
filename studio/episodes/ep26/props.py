XA=emp('xa',None,(.55,-.42,0));box('xa1',M['ink'],XA,(0,0,.4),(.98,.4,.8),.03);XD=[]
for k in range(3):
    x=-.31+.31*k;box('xa2',M['slot'],XA,(x,-.19,.41),(.27,.03,.7),.01);e=emp('xd',XA,(x-.135,-.21,.41));box('xa3',M[('steel','red','steel')[k]],e,(.135,0,0),(.27,.03,.7),.02);txt('xa4',str(7+k),M['white'],e,(.135,-.02,.18),.2);sph('xa5',M['gold'],e,(.22,-.03,-.05),.026)
    for z in(-.2,-.25,-.3): box('xa6',M['ink'],e,(.135,-.016,z),(.15,.004,.014),0)
    XD.append(e)
XM=mkcrate('b0','MIA',.2,'ink',.06)
XL=emp('xl',None,(0,0,0));box('xl1',M['gold'],XL,(0,0,0),(.2,.09,.17),.035);tor('xl2',M['chr'],XL,(0,0,.1),.065,.02,(1.571,0,0));sph('xl3',M['ink'],XL,(0,-.047,0),(.022,.006,.022))
def PROPS(t,d_,u,l,duck,toaster,onhead):
    on=d_ in('q3','q4','r3m');show(XA,on);show(XM,False);show(XL,False);XA.rotation_euler=(0,0,-.1);o=[0,0,0]
    if d_=='q3':
        o[0]=ease((u-.1)/.2);o[1]=ease((u-.55)/.2);duck((lp_(.1,.42,ease((u-.3)/.4)),-1.0,0),.1,.8,quack=abs(math.sin(t*11)));put(XM,(.57,-.62,.1),1)
    if d_=='q4':
        o[0]=1;o[1]=1;b=WS('q4','but')-.1;o[2]=ease((t-b)/.25);put(XM,(.38,-1.0,.47+.02*abs(math.sin(t*8))),.9,(0,0,.1));duck((.38,-1.0,0),.2,.95,quack=abs(math.sin(t*14))*(t>b),flap=t>b)
    if d_=='r3m':
        for k in range(3): v=pop((u-.1-.1*k)/.2) if u>.1+.1*k else 0;o[k]=max(0,1-ease((u+.1)/.15))
        put(XL,(.52,-.76,.32),1.7*(pop((u-.25)/.25) if u>.25 else 0),(0,.07*math.sin(t*30)*max(0,1-(u-.5)*2),0));duck((.98,-1.0,0),2.0+.2*math.sin(t*3),.75)
    for k,e in enumerate(XD): e.rotation_euler=(0,0,-1.75*o[k])
def CAM(t,d_,u,l,sh,c,g,f_):
    if d_=='q4' and t>WS('q4','but')-.06: c=V((-.5,-3.1,1.6));g=V((.2,.3,.68));f_=34
    if sh=='two' and not(d_=='q4' and f_>33.5): c.x+=.12;g.x+=.13
    return c,g,f_
