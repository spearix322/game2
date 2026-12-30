# reusable small props; every builder returns an empty that faces -y and stands on z=0
def CAM(t,d_,u,l,sh,c,g,f_): return c,g,f_
def put(e,loc,s=1,rot=(0,0,0)): show(e,s>.004);e.location=loc;e.scale=(max(.001,s),)*3;e.rotation_euler=rot
def mkbug():
    e=emp('bug',None,(0,0,0));sph('b1',M['red'],e,(0,.03,.115),(.15,.18,.115));sph('b2',M['black'],e,(0,-.13,.11),(.1,.08,.085));box('b3',M['black'],e,(0,.0,.135),(.012,.3,.2),.004)
    for s in(-1,1):
        sph('b4',M['white'],e,(s*.055,-.19,.165),.05);sph('b5',M['black'],e,(s*.05,-.232,.165),.025);sph('b6',M['black'],e,(s*.085,-.03,.195),(.035,.04,.02));sph('b6',M['black'],e,(s*.09,.09,.175),(.03,.035,.02))
        cyl('b7',M['black'],e,(s*.045,-.15,.24),.007,.1,(.3,s*.35,0),bev=0);sph('b8',M['red'],e,(s*.062,-.165,.29),.018)
        for k in range(3): cyl('b9',M['black'],e,(s*.15,-.08+.09*k,.05),.012,.12,(0,s*.7,0),bev=0)
    return e
def walk(e,t,k,loc,s=1,yaw=0): put(e,(loc[0],loc[1],loc[2]+.025*abs(math.sin(t*9+k))),s,(0,.09*math.sin(t*9+k),yaw+.18*math.sin(t*2.1+k*1.7)))
def arc(a,b,v,h=.4): v=min(1,max(0,v));return V(a).lerp(V(b),ease(v))+V((0,0,h*math.sin(math.pi*v)))
def mkcrate(m,label,s=.3,tm='white',ts=.1): e=emp('mc',None,(0,0,0));box('mc1',M[m] if isinstance(m,str) else m,e,(0,0,s/2),(s,s,s),.04);txt('mc2',label,M[tm],e,(0,-s/2-.006,s/2),ts);return e
def mkmini(m,eye='black'):
    e=emp('mn',None,(0,0,0));box('mn1',M[m] if isinstance(m,str) else m,e,(0,0,.21),(.34,.28,.28),.07)
    for s in(-1,1): box('mn2',M[eye],e,(s*.075,-.142,.24),(.045,.02,.08),.01);sph('mn3',M['white'],e,(s*.07,-.156,.262),.011);[box('mn4',M['ink'],e,(s*.09,y,.04),(.07,.07,.08),.02) for y in(-.07,.07)];box('mn5',M[m] if isinstance(m,str) else m,e,(s*.2,0,.19),(.09,.08,.08),.03)
    cyl('mn6',M['metal'],e,(0,0,.4),.01,.12,bev=0);sph('mn7',M['glow'],e,(0,0,.47),.03);return e
def mkmail(seal='red'):
    e=emp('ml',None,(0,0,0));box('ml1',M['white'],e,(0,0,.13),(.4,.03,.26),.012)
    for s in(-1,1): box('ml2',M['ink'],e,(s*.093,-.018,.19),(.215,.006,.01),0,(0,s*.52,0))
    cyl('ml3',M[seal],e,(0,-.02,.135),.038,.016,(1.571,0,0),bev=.004);return e
def mkpage(n=4):
    e=emp('pp_',None,(0,0,0));box('pp1',M['white'],e,(0,0,0),(.3,.4,.008),.002)
    for k in range(n): box('pp2',M['ink' if k else 'red'],e,(-.03*(k%2),.13-.075*k,.006),(.2-.06*(k%2),.018,.003),0)
    return e
