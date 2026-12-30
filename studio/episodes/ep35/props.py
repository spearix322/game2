random.seed(5);XP=[]
for k in range(46):
    e=emp('xp',None,(0,0,0));box('xp1',M['white' if k%5 else ('b0','pink','steel2','b1')[k//5%4]],e,(0,0,.016),(.44+random.uniform(-.02,.02),.5,.03),.004);XP.append((e,random.uniform(-.035,.035),random.uniform(-.03,.03),random.uniform(-.2,.2)))
XT=emp('xt',None,(0,0,0));box('xt1',M['lamp'],XT,(0,0,0),(.4,.02,.13),.01);txt('xt2','app.js',M['ink'],XT,(0,-.013,0),.1)
XN=[]
for k,(c,n) in enumerate((('b1','LOGIN'),('b0','CART'),('b2','PAY'))):
    e=emp('xn',None,(0,0,0));[box('xn1',M['white'],e,(.006*(-1)**j,0,.02+.034*j),(.3,.36,.03),.004) for j in range(3)];box('xn2',M[c],e,(0,-.19,.055),(.26,.015,.1),.008);txt('xn3',n,M['ink' if c=='b0' else 'white'],e,(0,-.2,.055),.07);XN.append(e)
def PROPS(t,d_,u,l,duck,toaster,onhead):
    on=d_ in('q3','q4');[show(e[0],False) for e in XP];show(XT,on);[show(e,False) for e in XN]
    if on:
        T=t-LN[ID['q3']]['t0'];n=30+int(min(16,max(0,(T-1.2)*4.5)));A=.055+.03*min(1,T/4);w=math.sin(t*2.3)*A+.012*math.sin(t*7)
        for k,(e,x,y,r) in enumerate(XP[:n]):
            z=.031*k;v=min(1,(T-1.2-(k-30)/4.5)/.18) if k>=30 else 1;h=z/1.4;show(e,True);e.location=(.52+x+w*h*h*3.2,-.46+y,z+.9*(1-max(0,v)));e.rotation_euler=(0,w*h*1.6,r)
        XT.location=(.52+w*.35*1.0,-.74,.3);XT.rotation_euler=(0,0,0)
        if d_=='q4': h=.031*n/1.4;duck((.52+w*h*h*3.2,-.46,.031*n+.02),-.2,.55,flap=abs(w)>.05,quack=abs(math.sin(t*9))*(abs(w)>.05))
    if d_=='r4m':
        for k,e in enumerate(XN): v=pop((u-.12*k)/.25) if u>.12*k else 0;put(e,(.18+.33*k,-.72+.1*(k%2),0),.98*v,(0,0,.06*(-1)**k))
def CAM(t,d_,u,l,sh,c,g,f_):
    if d_=='q4' and t>WS('q4','now')-.06: c=V((-.5,-3.3,.75));g=V((.26,.3,1.0));f_=33
    elif sh=='two': c.x+=.08;g.x+=.09
    return c,g,f_
