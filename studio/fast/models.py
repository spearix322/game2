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
