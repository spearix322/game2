RP=[V(p) for p in((.62,-.3,.34),(.62,-.3,.62),(.62,-.36,.86),(.62,-.56,.93),(.62,-.74,.72),(.62,-.8,.36),(.6,-.88,.06),(.57,-1.08,.025),(.52,-1.3,.03),(.5,-1.44,-.02),(.5,-1.49,-.3),(.5,-1.5,-.7),(.5,-1.5,-1.2))]
PTS=[RP[0]]
for a_,b_ in zip(RP,RP[1:]):
    n_=max(1,int((b_-a_).length/.02));PTS+=[a_.lerp(b_,k/n_) for k in range(1,n_+1)]
for _ in range(3): PTS=[PTS[0]]+[(PTS[k-1]+PTS[k]*2+PTS[k+1])/4 for k in range(1,len(PTS)-1)]+[PTS[-1]]
RS=[]
for k in range(len(PTS)//4):
    e=emp('rs',None,(0,0,0));box('rs1',M['white'],e,(0,0,0),(.4,.012,.094),0);box('rs4',M['ink'],e,(-.05*(1+k%3),.009,0),(.2,.006,.022),0) if k%2 else 0
    if k%2: box('rs2',M['ink'],e,(-.06,-.009,0),(.2,.006,.022),0);box('rs3',M['red'],e,(.13,-.009,0),(.07,.006,.026),0)
    RS.append(e)
PRN=emp('prn',None,(.62,-.3,0));box('pr1',M['mug'],PRN,(0,0,.17),(.62,.4,.34),.06);box('pr2',M['slot'],PRN,(0,0,.342),(.46,.06,.01),.002);txt('pr3','AI BILL',M['white'],PRN,(0,-.205,.17),.12)
def PROPS(t,d_,u,l,duck,toaster,onhead):
    on=d_ in('q3','q4');[show(e,False) for e in RS];show(PRN,on)
    a=LN[ID['q3']]['t0'];b=LN[ID['q4']]['t0']
    if on:
        n=8+(t-a)*3.2+max(0,t-b)*12;PRN.rotation_euler=(0,.012*math.sin(t*55),0)
        for k,e in enumerate(RS):
            if k>n: break
            j=4*k;p,q_=PTS[j],PTS[min(j+4,len(PTS)-1)];d=(q_-p).normalized();show(e,True);e.location=(p+q_)/2;e.rotation_euler=(math.atan2(-d.y,d.z)*-1*-1,0,0)
    if d_=='q3': z=ease(u/1.0);duck((lp_(1.2,.12,z),lp_(-1.15,-1.05,z),0),lp_(-1.2,.1,ease((u-.8)/.3)),.95,walk=1 if u<1 else 0,quack=abs(math.sin(t*9))*(u>1.1))
    if d_=='q4': duck((.12,-1.05,0),.1,.95,quack=abs(math.sin(t*16)),flap=t>WS('q4','forty'))
    if d_=='r3m': duck((.3+.95*max(0,u-.1),-.85,0),1.45,1.05,walk=1)
def CAM(t,d_,u,l,sh,c,g,f_):
    if d_=='q4' and t>WS('q4','forty')-.06: c=V((-.55,-3.1,1.7));g=V((.2,.3,.72));f_=34
    if d_=='q4' and t>WS('q4','in')-.06: c=V((.55,-3.2,.55));g=V((.22,.2,.72));f_=33
    return c,g,f_
