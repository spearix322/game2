import bpy,json,math,sys,os,random,time
from mathutils import Vector as V,Euler
S=__import__('os').environ['STUDIO_WORK']+'/';FPS=24
tl=json.load(open(S+'w/tl.json'));LN=tl['lines']
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;C=sc.collection
def lin(h): 
    h=h.lstrip('#');return [((int(h[i:i+2],16)/255+.055)/1.055)**2.4 if int(h[i:i+2],16)>10 else int(h[i:i+2],16)/255/12.92 for i in(0,2,4)]+[1]
def mat(n,c,r=.42,coat=.25,em=0,sss=0):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED');I=b.inputs
    I['Base Color'].default_value=lin(c);I['Roughness'].default_value=r;I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=.25
    if em: I['Emission Color'].default_value=lin(c);I['Emission Strength'].default_value=em
    if sss: I['Subsurface Weight'].default_value=sss;I['Subsurface Scale'].default_value=.08;I['Subsurface Radius'].default_value=(1,.4,.25)
    return m
def reg(o,n,m,p,loc,rot=(0,0,0),sc_=(1,1,1)):
    o.name=n
    if m: o.data.materials.append(m)
    o.parent=p;o.location=loc;o.rotation_euler=rot;o.scale=sc_ if hasattr(sc_,'__len__') else (sc_,)*3
    return o
def smooth(o):
    for f in o.data.polygons:f.use_smooth=True
def sph(n,m,p,loc,s,rot=(0,0,0),seg=40):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=seg//2,radius=1);o=bpy.context.object;smooth(o);return reg(o,n,m,p,loc,rot,s)
def box(n,m,p,loc,s,bev=.05,rot=(0,0,0),seg=6):
    bpy.ops.mesh.primitive_cube_add(size=1);o=bpy.context.object;o.data.transform(__import__('mathutils').Matrix.Diagonal((*s,1)));
    if bev: b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=seg;smooth(o)
    return reg(o,n,m,p,loc,rot)
def cyl(n,m,p,loc,r,h,rot=(0,0,0),r2=None,bev=.01):
    bpy.ops.mesh.primitive_cone_add(vertices=48,radius1=r,radius2=r if r2 is None else r2,depth=h);o=bpy.context.object;smooth(o)
    b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=3;b.limit_method='ANGLE';return reg(o,n,m,p,loc,rot)
def tor(n,m,p,loc,R,r,rot=(0,0,0),s=(1,1,1)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=56,minor_segments=16);o=bpy.context.object;smooth(o);return reg(o,n,m,p,loc,rot,s)
def emp(n,p,loc):
    o=bpy.data.objects.new(n,None);C.objects.link(o);o.parent=p;o.location=loc;return o
FT=bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf')
def txt(n,s,m,p,loc,size,rot=(math.pi/2,0,0),ex=.004):
    c=bpy.data.curves.new(n,'FONT');c.body=s;c.font=FT;c.size=size;c.extrude=ex;c.align_x='CENTER';c.align_y='CENTER';o=bpy.data.objects.new(n,c);C.objects.link(o);return reg(o,n,m,p,loc,rot)
M=dict(skin=mat('skin','#f0b088',.45,.15,sss=.25),blush=mat('blush','#ef7f74',.55,.1),nose=mat('nose','#ee9a78',.4,.3,sss=.2),hair=mat('hair','#7a2f16',.5,.3),
 white=mat('white','#f6f4ef',.15,.8),black=mat('black','#0a0709',.12,1),mouth=mat('mouth','#3d0810',.4,.3),tongue=mat('tongue','#e0606a',.4,.4),teeth=mat('teeth','#fbf7ee',.25,.5),
 hood=mat('hood','#f07fa8',.7,0),hood2=mat('hood2','#c95c86',.7,0),bot=mat('bot','#e8622c',.33,.6),bot2=mat('bot2','#c94d1e',.35,.5),pink=mat('pink','#ff93b4',.5,.2),
 desk=mat('desk','#a8683a',.45,.3),wall=mat('wall','#caa56a',.85,0),wall2=mat('wall2','#1f8f8a',.8,0),cream=mat('cream','#f3ead8',.6,.1),ink=mat('ink','#181428',.5,.1),
 lamp=mat('lamp','#f0b93a',.35,.6),bulb=mat('bulb','#ffd9a0',em=14),metal=mat('metal','#22202e',.3,.6),glow=mat('glow','#ffd45e',em=5),neon=mat('neon','#ff4fa0',em=5),mug=mat('mug','#3b63d8',.3,.7),leaf=mat('leaf','#3f9a55',.5,.3),specs=mat('specs','#1b1830',.2,.9))
# ---- set
box('desk',M['desk'],None,(1.6,0,-.1),(9,2.6,.2),.06)
box('wall',M['wall'],None,(1.6,3.6,2),(14,.2,9),0)
box('floor',M['ink'],None,(1.6,1,-2.5),(14,8,.1),0)
box('panel',M['wall2'],None,(1.75,3.45,2),(1.0,.12,9),.04)
box('poster',M['cream'],None,(-1.25,3.44,2.5),(1.25,.06,1.7),.02);txt('pt','NO\nENTRY',M['ink'],None,(-1.25,3.39,2.55),.33)
for z in(1.55,): 
    box('shelf',M['desk'],None,(4.4,3.2,z+1.3),(2.6,.55,.09),.02)
random.seed(4)
x=3.3
for k in range(11):
    w=random.uniform(.12,.2);h=random.uniform(.5,.8);box('bk',random.choice([M['mug'],M['lamp'],M['cream'],M['hood'],M['bot'],M['pink']]),None,(x,3.15,2.9+h/2),(w,.4,h),.02);x+=w+.012
tor('neon',M['neon'],None,(.55,3.42,3.05),.33,.03,(math.pi/2,0,0));txt('nt','404',M['neon'],None,(.55,3.4,3.05),.27)
# lamp
L=emp('lamp',None,(-1.35,.35,0));cyl('lb',M['lamp'],L,(0,0,.04),.22,.08);cyl('l1',M['lamp'],L,(-.1,0,.5),.03,.95,(0,-.2,0));cyl('l2',M['lamp'],L,(.05,0,1.18),.03,.62,(0,.95,0))
cyl('ls',M['lamp'],L,(.36,0,1.28),.3,.34,(0,-.45,0),.1);sph('bulb',M['bulb'],L,(.42,0,1.13),.1)
# mug, plant
cyl('mug',M['mug'],None,(1.02,.25,.15),.13,.3,bev=.03);tor('mh',M['mug'],None,(1.17,.25,.15),.075,.022,(math.pi/2,0,0))
cyl('pot',M['cream'],None,(1.55,.7,.15),.13,.3,r2=.18)
for k in range(9): a=k*2.4;sph('lf',M['leaf'],None,(1.55+.13*math.cos(a),.7+.13*math.sin(a),.45+.05*(k%3)),(.05,.1,.22),(.5*math.sin(a)*-1,.5*math.cos(a),a))
# ---- MAX
MX=emp('max',None,(.12,1.55,0));body=emp('mbody',MX,(0,0,0))
sph('torso',M['hood'],body,(0,0,-.1),(.72,.48,.85));tor('hd',M['hood2'],body,(0,.02,.62),.33,.13,(.12,0,0),(1.15,1,1))
cyl('neck',M['skin'],body,(0,0,.7),.16,.3)
for s in(-1,1): cyl('str',M['cream'],body,(s*.12,-.44,.35),.014,.3,(.25,0,0));sph('stre',M['cream'],body,(s*.12,-.49,.2),.025)
hd=emp('mhead',body,(0,0,.78))
sph('head',M['skin'],hd,(0,0,.52),(.6,.55,.58),seg=64)
for s in(-1,1): sph('ear',M['skin'],hd,(s*.6,.03,.46),(.09,.07,.13));sph('eari',M['nose'],hd,(s*.625,-.02,.46),(.05,.045,.08))
for (x,y,z,r,sx) in [(-.4,-.02,.93,.25,1.1),(-.12,-.22,1.03,.25,1.2),(.2,-.24,1.06,.27,1.25),(.45,-.05,.93,.23,1),(.02,.08,1.14,.32,1.3),(-.5,.18,.72,.22,1),(.53,.2,.72,.22,1),(0,.33,.8,.42,1.25),(.33,-.36,.96,.15,1.35),(.1,-.05,1.38,.12,1)]:
    sph('hair',M['hair'],hd,(x,y,z),(r*sx,r,r*.85),(0,-x*.5,0))
eyes={}
for s in(-1,1):
    e=emp('eye',hd,(s*.215,-.46,.58));sph('ball',M['white'],e,(0,0,0),(.145,.1,.165));p=emp('pp',e,(0,0,0));sph('pu',M['black'],p,(0,-.09,0),(.076,.03,.086));sph('hl',M['white'],p,(.026,-.12,.034),(.022,.01,.024));eyes[s]=(e,p)
    tor('gl',M['specs'],hd,(s*.215,-.565,.58),.195,.02,(math.pi/2,0,0))
    cyl('gt',M['specs'],hd,(s*.505,-.29,.6),.016,.56,(math.pi/2,0,-s*.36))
    sph('ck',M['blush'],hd,(s*.4,-.385,.33),(.095,.05,.062),(0,0,s*.75))
cyl('gb',M['specs'],hd,(0,-.565,.6),.018,.08,(0,math.pi/2,0));sph('nose',M['nose'],hd,(0,-.61,.42),(.095,.09,.088))
brow={s:sph('brow',M['hair'],hd,(s*.215,-.54,.83),(.12,.035,.028)) for s in(-1,1)}
mmo=emp('mmo',hd,(0,-.522,.235));mm=sph('mm',M['mouth'],mmo,(0,0,0),(.12,.04,.03));mt=sph('mt',M['tongue'],mmo,(0,-.03,-.02),(.06,.02,.02));mth=box('mth',M['teeth'],mmo,(0,-.03,.03),(.12,.02,.03),.008)
arm={}
def limb(n,m,r):
    o=cyl(n,m,None,(0,0,0),r,1,bev=0);return o
def setlimb(o,a,b):
    d=b-a;o.location=(a+b)/2;o.rotation_mode='QUATERNION';o.rotation_quaternion=d.to_track_quat('Z','Y');o.scale=(1,1,d.length)
for s in(-1,1):
    arm[s]=(limb('ua',M['hood'],.15),limb('fa',M['hood'],.135),sph('elb',M['hood'],None,(0,0,0),.15),sph('sho',M['hood'],None,(0,0,0),.17),sph('hand',M['skin'],None,(0,0,0),(.13,.12,.13)),sph('thumb',M['skin'],None,(0,0,0),.055),sph('cuff',M['hood2'],None,(0,0,0),(.15,.15,.15)))
# ---- BOT
BT=emp('bot',None,(-.38,-.45,0));bb=emp('bbody',BT,(0,0,.12))
box('bcube',M['bot'],bb,(0,0,.34),(.84,.66,.66),.15,seg=10)
legs=[box('leg',M['bot2'],BT,(x,y,.07),(.13,.13,.16),.045) for y in(-.17,.17) for x in(-.27,-.09,.09,.27)]
cyl('ant',M['metal'],bb,(0,0,.74),.016,.18);sph('antb',M['glow'],bb,(0,0,.86),.055)
be={}
for s in(-1,1):
    e=emp('be',bb,(s*.18,-.325,.4));box('bq',M['black'],e,(0,0,0),(.105,.05,.19),.024);h=emp('bh',e,(0,0,0));sph('h1',M['white'],h,(.012,-.026,.045),(.019,.006,.022));sph('h2',M['white'],h,(-.018,-.026,-.045),(.012,.007,.013));be[s]=(e,h)
    sph('bc',M['pink'],bb,(s*.305,-.322,.24),(.062,.02,.05))
bm=sph('bm',M['mouth'],bb,(0,-.326,.22),(.06,.02,.02));bt=sph('bt',M['tongue'],bb,(0,-.343,.2),(.03,.008,.01))
ba={s:emp('ba',bb,(s*.41,0,.32)) for s in(-1,1)}
for s in(-1,1): box('bar',M['bot2'],ba[s],(s*.1,0,0),(.24,.15,.15),.06)
PL=emp('plate',None,(-.38,-1.0,.0));box('pl',M['cream'],PL,(0,0,.085),(.5,.05,.17),.015,(-.25,0,0));txt('plt','Claude',M['ink'],PL,(0,-.032,.09),.115,(math.pi/2-.25,0,0))
# ---- EP10 props: door without walls, brick walls, duck
M.update(new=mat('new','#3a2b7a',.35,.5),pagen=mat('pagen','#fffaf0',.6,.1),red=mat('red','#e02c3c',.4,.4))
M.update(duck=mat('duck','#ffd021',.25,.9),beak=mat('beak','#ff7a1c',.3,.7),door=mat('door','#2f6fd0',.35,.5),frame=mat('frame','#f3ead8',.5,.1),brick=mat('brick','#b5503a',.7,0),mort=mat('mort','#d9c4a8',.8,0),gold=mat('gold','#ffb81f',.2,.9))
DO=emp('do',None,(.42,-.3,0));box('dop',M['door'],DO,(0,0,.4),(.42,.05,.78),.015)
for s_ in(-1,1): box('dof',M['frame'],DO,(s_*.24,0,.42),(.07,.1,.84),.012)
box('dot',M['frame'],DO,(0,0,.86),(.55,.1,.07),.012);sph('dok',M['gold'],DO,(.14,-.045,.38),(.03,.03,.03));txt('dox','FORM',M['white'],DO,(0,-.032,.62),.135)
WL={}
for s_ in(-1,1):
    w_=emp('wl',DO,(s_*.42,.0,0));box('wlm',M['mort'],w_,(0,0,.37),(.29,.09,.74),.005);WL[s_]=w_
    for r_ in range(6):
        for c_ in range(2):
            box('wlb',M['brick'],w_,(-.075+.15*c_+(.03 if r_%2 else -.0)*(1 if c_==0 else -1),0,.065+.122*r_),((.155 if (r_%2)==c_ else .115),.11,.1),.01)
DK=emp('duck',None,(0,0,0))
sph('dkb',M['duck'],DK,(0,.02,.13),(.2,.22,.145));sph('dkt',M['duck'],DK,(0,.22,.2),(.07,.1,.06),(-.6,0,0))
DH=emp('dkh',DK,(0,-.07,.33));sph('dkhd',M['duck'],DH,(0,0,0),.135)
sph('bk1',M['beak'],DH,(0,-.15,-.03),(.075,.075,.02));bk2=sph('bk2',M['beak'],DH,(0,-.135,-.055),(.055,.055,.014))
GLS=emp('dgl',DH,(0,-.125,.035))
for s in(-1,1): box('dg',M['black'],GLS,(s*.062,0,0),(.105,.03,.07),.014)
box('dgb',M['black'],GLS,(0,0,.022),(.2,.02,.02),.005)
WG={s:sph('wg',M['duck'],DK,(s*.19,.0,.13),(.05,.13,.085),(0,0,s*-.3)) for s in(-1,1)}
SG=emp('sign',bb,(0,-.06,1.03));box('sgb',M['cream'],SG,(0,0,0),(1.0,.04,.33),.03);SA=txt('sg1','X',M['ink'],SG,(0,-.026,0),.13);SB=txt('sg2','CHECK TWICE',M['ink'],SG,(0,-.026,0),.14);SD=txt('sg3','0 REPORTS',M['red'],SG,(0,-.026,0),.145)
def show(o,v):
    for c in [o]+list(o.children_recursive): c.hide_render=not v
WS=lambda n,w:next(x[1] for x in LN[n]['words'] if x[0].lower().strip('.,!?')==w)
# ---- MONITOR set
MO=emp('mon',None,(4.3,.55,0));box('mf',M['metal'],MO,(0,0,1.36),(1.78,.12,1.78),.06);cyl('ms',M['metal'],MO,(0,.1,.25),.07,.5);cyl('mb',M['metal'],MO,(0,.05,.03),.4,.06)
bpy.ops.mesh.primitive_plane_add(size=1.64);scr=reg(bpy.context.object,'scr',None,MO,(0,-.066,1.36),(math.pi/2,0,0))
sm=bpy.data.materials.new('scr');sm.use_nodes=True;nt=sm.node_tree;nt.nodes.clear();ti=nt.nodes.new('ShaderNodeTexImage');em=nt.nodes.new('ShaderNodeEmission');ou=nt.nodes.new('ShaderNodeOutputMaterial');em.inputs[1].default_value=1.75;nt.links.new(ti.outputs[0],em.inputs[0]);nt.links.new(em.outputs[0],ou.inputs[0]);scr.data.materials.append(sm)
# ---- lights
def area(n,loc,tgt,sz,e,c):
    d=bpy.data.lights.new(n,'AREA');d.size=sz;d.energy=e;d.color=lin(c)[:3];o=bpy.data.objects.new(n,d);C.objects.link(o);o.location=loc;o.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler();return o
area('key',(-2.6,-2.6,3.2),(0,.6,.8),1.6,180,'#ffd6a8');area('rim',(2.6,2.9,3.0),(0,1.2,1.2),1.2,170,'#ff6a3c');area('rimb',(-2.4,3.0,2.6),(0,1.2,1.1),1.2,130,'#5a6cff');area('fill',(2.4,-3,1.6),(0,.5,.8),2.5,45,'#8f9cff')
area('wl',(-.6,2.2,4.4),(-.4,3.6,2),1.5,70,'#8a6cff')
area('k2',(2.6,-2.6,2.6),(4.3,-.5,.4),1.4,75,'#ffd0a0');area('w2',(4.6,1.8,4),(4.4,3.6,2),1.5,70,'#8a6cff')
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;bg=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND');bg.inputs[0].default_value=lin('#3a3c7c');bg.inputs[1].default_value=.35
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam'));C.objects.link(cam);sc.camera=cam;cam.data.dof.use_dof=True;cam.data.sensor_fit='VERTICAL';cam.data.sensor_height=36
# ---- anim
VIS={}
for c in 'ɑaʌɐæ': VIS[c]=(1,.95)
for c in 'ɛeəɜɚᵻɪiAIW': VIS[c]=(.55,1.15)
for c in 'ɔoOuʊwY': VIS[c]=(.7,.62)
for c in 'mbp': VIS[c]=(.0,1)
for c in 'fv': VIS[c]=(.15,1)
for c in 'tdnszlkɡgθðʃʒŋhjɹɾʔʤʧ': VIS[c]=(.3,.95)
def mouth(sp,t):
    o=wd=ws=0
    for l in LN:
        if l['sp']!=sp or t<l['t0']-.1 or t>l['t1']+.1: continue
        for p,a,b in l['ph']:
            if p not in VIS: continue
            k=max(0,1-max(a-t,t-b,0)/.06)
            if k: o+=VIS[p][0]*k;wd+=VIS[p][1]*k;ws+=k
    return (o/ws*min(1,ws),1+(wd/ws-1)*min(1,ws)) if ws else (0,1)
def bl(sp,t):
    k=0
    for j in range(40):
        c=(1.1 if sp=='max' else 2.0)+j*2.7+.7*math.sin(j*5.1)
        k=max(k,1-abs(t-c)/.09)
    return max(0,k)
def ease(u): u=min(1,max(0,u));return u*u*(3-2*u)
def pop(u): # overshoot
    u=min(1,max(0,u));return 1+2.2*(u-1)**3+1.2*(u-1)**2
def pose(f):
    t=f/FPS;i=max([k for k,l in enumerate(LN) if l['t0']-.06<=t] or [0]);l=LN[i];u=t-l['t0'];D=(LN[i+1]['t0'] if i+1<len(LN) else tl['dur'])-l['t0'];sh=l['shot'];q=u/D;S_=sh[0]=='s'
    mt_=l['sp']=='max' and u<l['t1']-l['t0'];bt_=l['sp']=='bot' and u<l['t1']-l['t0']
    two=sh=='two'
    # Max
    o,wd=mouth('max',t);a=1 if mt_ else 0
    angry={}.get(i,0);sup={1:.8,3:.6}.get(i,0);hap={0:.9,8:1}.get(i,0)
    body.scale=(1,1,1+.012*math.sin(t*2.4)+.03*a*abs(math.sin(t*5)));body.location=(0,-.05*a,0)
    lk=(-.55,-.35) if two else (0,0)
    if i in(0,1,8): lk=(.4,-.35)
    hd.rotation_euler=(.06*math.sin(t*4.3)*a+(.1 if two else .0)+(-.08 if sup else 0),.07*math.sin(t*2.1+i)+(.16 if i==3 else 0),(-.3 if two else 0)+.10*math.sin(t*1.7+i)*(1+a)+(.13*math.sin(t*15) if i==99 else 0))
    k=bl('max',t)
    for s in(-1,1):
        e,p=eyes[s];z=(1+.16*sup-.12*angry)*(1-.93*k);e.scale=(1+.05*sup,1,z);p.rotation_euler=(-lk[1]*-.6,0,lk[0]*.75);p.scale=(1-.18*sup,1,1-.18*sup)
        brow[s].location=(s*.215,-.545,.83+.07*sup-.035*angry+.02*a*math.sin(t*6)+(.05 if i==3 and s>0 else 0));brow[s].rotation_euler=(0,s*(.38*angry-.2*sup-.1*hap),0)
    h=.018+.105*o;mm.scale=(.115*wd*(1+.25*hap*(1-o*.5)),.04,h);mt.location=(0,-.026,-h*.45);mt.scale=(.065*wd,.02,h*.42);mth.location=(0,-.03,h*.62);mth.scale=(wd,1,min(1,max(.05,o*1.2)));mth.hide_render=o<.3;mt.hide_render=o<.2
    # arms
    B=V((.12,1.55,0));bob=.05*math.sin(t*7)*a
    for s in(-1,1):
        sho=B+V((s*.55,0,.42));up=0
        rest=V((s*.5+.12,.78,.12));g=rest
        ee=ease(u/.25)*ease((D-u)/.2+.3)
        if i==3: g=rest.lerp(V((s*.78+.12,.95,.62+bob*1.5)),ee)
        if i==0: g=rest.lerp(V((s*.72+.12,.98,.62+bob*1.5)),ease(u/.3))
        if i==99: g=V((s*.72+.12,.95,1.05+bob+.03*math.sin(t*24+s)))
        if i==8: g=rest.lerp(V((s*.85+.12,1.2,1.3+.08*math.sin(t*11+s))),pop((t-WS(8,'decides')-.35)/.35) if t>WS(8,'decides')+.35 else 0)
        mid=(sho+g)/2+V((s*.2,.05,-.18));ua,fa,el,so,ha,th,cu=arm[s];setlimb(ua,sho,mid);setlimb(fa,mid,g);el.location=mid;so.location=sho;ha.location=g;d=(g-mid).normalized();ha.location=g+d*.1;th.location=g+d*.14+V((-s*.1,-.05,.05));cu.location=g
    # Bot
    if S_: BT.location=(3.93,-.75,0);BT.scale=(.8,)*3;BT.rotation_euler=(0,0,.3)
    else: BT.location=(-.38,-.45,0);BT.scale=(1,)*3;BT.rotation_euler=(0,0,.0)
    PL.hide_render=False
    a=1 if bt_ else 0;o,wd=mouth('bot',t)
    hop=0
    if i==99: hop=.16*abs(math.sin(min(u,.8)/.4*math.pi))*(u<.8)
    if i==8: v=t-LN[8]['t1']-.1;hop=.16*abs(math.sin(v/.4*math.pi))*(0<v<.8)
    sq=1+.035*math.sin(t*11)*a+.015*math.sin(t*3)
    bb.location=(0,0,.12+hop);bb.scale=(1/math.sqrt(sq),1/math.sqrt(sq),sq)
    for g in legs:g.location.z=.07+hop
    yaw=0
    if two: yaw=.45 if i in(0,1,8) else 0
    if i==99: yaw=.35*math.sin(u*17)
    if S_: yaw=.0+.5*max(0,math.sin(u*1.3-.6))
    bb.rotation_euler=(.05*math.sin(t*5)*a+0,.06*math.sin(t*3.2)*(.4+a)+0,yaw+.05*math.sin(t*1.9))
    k=bl('bot',t);shy=0;hp=1 if i==8 else 0
    for s in(-1,1):
        e,h=be[s];e.scale=(1,1,(1+.08*hp)*(1-.92*k));h.location=((.016*math.sin(u*1.5) if shy else (.014 if two or S_ else 0)),0,(.015 if S_ or two else 0))
        r=.25*math.sin(t*4+s)*.4
        if a: r=.45*math.sin(t*6+s*1.2)
        if (i==8 and t>LN[8]['t1']): r=.9+.4*math.sin(t*12)
        if S_ and s>0: r=.95+.18*math.sin(t*6)
        if shy: r=-.5+.1*math.sin(t*6)
        if i==4 and u>.3: r=1.0+.1*math.sin(t*10+s)
        ba[s].rotation_euler=(0,-s*r,0)
    h=.013+.062*o;bm.scale=(.058*wd*(1+.25*hp),.02,h);bt.location=(0,-.342,.22-h*.45);bt.scale=(.032*wd,.008,h*.4);bt.hide_render=o<.2
    # props
    show(DO,i in(0,1,8));show(DK,i in(0,1,8));show(SG,i==4);SA.hide_render=True;SB.hide_render=i!=4;SD.hide_render=True
    DO.rotation_euler=(0,0,-.12);DO.scale=(.9,)*3;v=min(1,t/.22);DO.location=(.44,-.3,1.7*(1-v*v))
    wb=.05*abs(math.sin(t*9));DH.rotation_euler=(.1*math.sin(t*9),0,.12*math.sin(t*4));DK.scale=(.62,)*3
    if i==0: DK.location=(.86,.12,0);DK.rotation_euler=(0,0,-.9)
    if i==1:  # the duck simply walks around the door
        P_=[V((.86,.12,0)),V((.80,-.2,0)),V((.74,-.55,0)),V((.44,-.75,0))];z=ease((u-.1)/1.5)*2.999;n=int(z);p=P_[n].lerp(P_[n+1],z-n);DK.location=(p.x,p.y,wb*(z<2.95));DK.rotation_euler=(0,.09*math.sin(t*9)*(z<2.95),(-.5,-.35,-1.1)[n]*(1-max(0,z-2)))
    if i==8:
        w0=WS(8,'server')
        for s_ in(-1,1):
            v=min(1,max(0,(t-w0-(.0 if s_<0 else .1))/.22));WL[s_].location=(s_*.42,0,2.6*(1-v*v))
        k_=WS(8,'decides')+.3;b_=max(0,t-k_);DK.location=(.44,-.68-.10*min(1,b_/.15)+.0,.10*abs(math.sin(min(b_,.3)/.3*math.pi)));DK.rotation_euler=(0,.25*math.sin(b_*16)*math.exp(-b_*4),2.7-(2.9*ease((b_-.45)/.35)))
    else:
        for s_ in(-1,1): show(WL[s_],False)
    if i==4:
        a0=WS(4,'check')-.15;SG.scale=(max(.01,.88*pop((t-a0)/.25)) if t>a0 else .001,)*3;SG.rotation_euler=(0,.05*math.sin(t*6),0)
    # Camera
    P=q
    if sh=='max':
        sg=1 if i%4==0 else -1
        c=V((.12+sg*(.22-.12*P),-2.35+.28*ease(P),1.18));g=V((.12,1.55,1.22));f_=38;fd=V((.12,1.05,1.3))
    elif sh=='bot':
        c=V((-.02-.25*P,-3.05+.25*P,.62));g=V((-.38,-.45,.68));f_=43;fd=V((-.38,-.8,.4))
    elif two:
        c=V((-.75+.3*P,-3.6+.2*P,1.25));g=V((.0,.9,.92));f_=33;fd=V((-.1,.1,.6))
    else:
        n=int(sh[1]);z=ease(P);c=V((4.3+(.22 if n%2 else -.22)*(1-z),-4.35+.2*z,1.1));g=V((4.3,.4,1.03));f_=43.5;fd=V((4.2,.3,1))
    cam.location=c;cam.rotation_euler=(g-c).to_track_quat('-Z','Y').to_euler();cam.data.lens=f_;cam.data.dof.focus_distance=(fd-c).length;cam.data.dof.aperture_fstop=8 if S_ else 3.2 if not two else 5.6
    # handheld
    cam.location+=V((.006*math.sin(t*1.3),0,.006*math.sin(t*1.7+1)))
    if S_:
        p=S+f'w/scr/{sh}_{f:05d}.png'
        if ti.image: bpy.data.images.remove(ti.image)
        ti.image=bpy.data.images.load(p)
    return sh
sc.render.engine='CYCLES';cy=sc.cycles;cy.samples=int(os.environ.get('SPP',16));cy.use_adaptive_sampling=False;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.denoising_quality=os.environ.get('DQ','HIGH');cy.denoising_input_passes='RGB_ALBEDO_NORMAL'
cy.max_bounces=int(os.environ.get('MB',4));cy.diffuse_bounces=int(os.environ.get('DB',2));cy.glossy_bounces=2;cy.transmission_bounces=0;cy.caustics_reflective=cy.caustics_refractive=False;cy.sample_clamp_indirect=3
sc.render.use_persistent_data=True;sc.render.resolution_x,sc.render.resolution_y=(int(v) for v in os.environ.get('RES','720x1280').split('x'));sc.render.resolution_percentage=100
sc.view_settings.view_transform='AgX';
try: sc.view_settings.look='AgX - Medium High Contrast'
except Exception as e: print(e)
sc.view_settings.exposure=.35;sc.render.image_settings.file_format='PNG';sc.render.image_settings.compression=15
out=os.environ.get('OUT',S+'w/fr/');os.makedirs(out,exist_ok=True)
N=int(tl['dur']*FPS)
ALL=not(len(sys.argv)>1 and sys.argv[1]!='all')
fr=sorted(range(N),key=lambda f:(0 if f%8==0 else 1 if f%4==0 else 2,f)) if ALL else [int(a) for a in sys.argv[1].split(',')]
for f in fr:
    p=f'{out}{f:05d}.png'
    if ALL:
        try: open(p+'.lock','x').close()
        except FileExistsError: continue
    s0=time.time();sh=pose(f)
    if ALL: sc.render.resolution_x,sc.render.resolution_y=(720,1280) if sh[0]=='s' else (576,1024)
    sc.render.filepath=p;bpy.ops.render.render(write_still=True);print('F',f,round(time.time()-s0,2),flush=True)
