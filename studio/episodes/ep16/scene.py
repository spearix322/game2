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
def bump(m,kind,sc_,st,dist=.02):
    nt=m.node_tree;b=next(x for x in nt.nodes if x.type=='BSDF_PRINCIPLED');tc=nt.nodes.new('ShaderNodeTexCoord');bp=nt.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=st;bp.inputs['Distance'].default_value=dist
    if kind=='knit': t=nt.nodes.new('ShaderNodeTexWave');t.wave_type='BANDS';t.bands_direction='X';t.inputs['Scale'].default_value=sc_;t.inputs['Distortion'].default_value=1.5;t.inputs['Detail'].default_value=1
    else:
        t=nt.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=sc_;t.inputs['Detail'].default_value=3
    mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value={'wood':(.35,5,5),'hair':(6,6,1),'knit':(1,1,1)}.get(kind,(1,1,1));nt.links.new(tc.outputs['Object'],mp.inputs[0]);nt.links.new(mp.outputs[0],t.inputs[0])
    nt.links.new(t.outputs[0] if kind!='knit' else t.outputs[1],bp.inputs['Height']);nt.links.new(bp.outputs[0],b.inputs['Normal'])
    if kind=='wood':
        c=b.inputs['Base Color'].default_value;rp=nt.nodes.new('ShaderNodeValToRGB');rp.color_ramp.elements[0].color=[v*.5 for v in c[:3]]+[1];rp.color_ramp.elements[1].color=[min(1,v*1.35) for v in c[:3]]+[1];rp.color_ramp.elements[0].position=.3;rp.color_ramp.elements[1].position=.7;nt.links.new(t.outputs[0],rp.inputs[0]);nt.links.new(rp.outputs[0],b.inputs['Base Color'])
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
 hood=mat('hood','#e2574a',.75,0),hood2=mat('hood2','#b03f35',.75,0),iris=mat('iris','#7a4a1e',.2,.8),lid=mat('lid','#e59f76',.5,.1,sss=.2),slat=mat('slat','#8a5532',.5,.2),drk=mat('drk','#5a3420',.55,.2),bot=mat('bot','#e8622c',.33,.6),bot2=mat('bot2','#c94d1e',.35,.5),pink=mat('pink','#ff93b4',.5,.2),
 desk=mat('desk','#a8683a',.45,.3),wall=mat('wall','#6f7fb5',.9,0),wall2=mat('wall2','#5a3f9e',.8,0),cream=mat('cream','#f3ead8',.6,.1),ink=mat('ink','#181428',.5,.1),
 lamp=mat('lamp','#f0b93a',.35,.6),bulb=mat('bulb','#ffd9a0',em=14),metal=mat('metal','#22202e',.3,.6),glow=mat('glow','#ffd45e',em=5),neon=mat('neon','#ff4fa0',em=5),mug=mat('mug','#3b63d8',.3,.7),leaf=mat('leaf','#3f9a55',.5,.3),specs=mat('specs','#1b1830',.2,.9))
bump(M['hood'],'knit',14,.35);bump(M['hood2'],'knit',18,.4);bump(M['hair'],'hair',5,.5,.03);bump(M['desk'],'wood',2.2,.12);bump(M['slat'],'wood',3,.15);bump(M['drk'],'wood',2,.1);bump(M['wall'],'noise',30,.08)
WIDE=os.environ.get('ASPECT')=='16x9'
# ---- set
MW=[]
box('desk',M['desk'],None,(1.6,0,-.1),(16 if WIDE else 9,2.6,.2),.06)
box('wall',M['wall'],None,(1.6,3.6,2),(34 if WIDE else 14,.2,9),0)
box('floor',M['ink'],None,(1.6,1,-2.5),(34 if WIDE else 14,8,.1),0)
WM=bpy.data.materials.new('win');WM.use_nodes=True;wn=WM.node_tree;wn.nodes.clear();wa=wn.nodes.new('ShaderNodeTexImage');wb=wn.nodes.new('ShaderNodeTexImage');wx=wn.nodes.new('ShaderNodeMixRGB');we=wn.nodes.new('ShaderNodeEmission');wo=wn.nodes.new('ShaderNodeOutputMaterial')
wn.links.new(wa.outputs[0],wx.inputs[1]);wn.links.new(wb.outputs[0],wx.inputs[2]);wn.links.new(wx.outputs[0],we.inputs[0]);wn.links.new(we.outputs[0],wo.inputs[0])
WIN=emp('win',None,(-1.12,3.46,2.45));bpy.ops.mesh.primitive_plane_add(size=1);reg(bpy.context.object,'wv',None,WIN,(0,-.03,0),(math.pi/2,0,0),(1.7,2.3,1)).data.materials.append(WM)
for a_ in(-1,1): box('wf',M['cream'],WIN,(a_*.88,-.06,0),(.1,.14,2.5),.02);box('wf',M['cream'],WIN,(0,-.06,a_*1.18),(1.86,.14,.1),.02)
box('wf',M['cream'],WIN,(0,-.05,0),(.05,.08,2.3),.01);box('wf',M['cream'],WIN,(0,-.05,.25),(1.7,.08,.05),.01);box('wsill',M['cream'],WIN,(0,-.16,-1.24),(2.05,.34,.07),.02)
cyl('wp',M['bot'],WIN,(.55,-.2,-1.1),.09,.2,r2=.12)
for k in range(7): a=k*2.4;sph('wl_',M['leaf'],WIN,(.55+.09*math.cos(a),-.2+.09*math.sin(a),-.9+.04*(k%3)),(.035,.07,.17),(.5*math.sin(a)*-1,.5*math.cos(a),a))
for k in range(9): box('slat',M['slat'],None,(1.0+.17*k,3.44,2),(.095,.1,9),.015)
M.update(led=mat('led','#ffc27a',em=9),wire=mat('wire','#2a2438',.6,0),strip=mat('strip','#6a7cff',em=6))
for k in range(17):
    q_=k/16*4-2;x_=-2.6+k*.36;z_=3.62-.16*(1-((k%4)-2)**2/4);sph('led',M['led'],None,(x_,3.2,z_),(.04,.04,.05),seg=16)
    if k<16: x2=x_+.36;z2=3.62-.16*(1-(((k+1)%4)-2)**2/4);d_=V((x2-x_,0,z2-z_));o_=cyl('w_',M['wire'],None,(x_+.18,3.2,(z_+z2)/2+.03),.008,d_.length,bev=0);o_.rotation_euler=(0,math.atan2(d_.x,d_.z),0)
box('front',M['drk'],None,(1.6,-1.1,-1.35),(16 if WIDE else 9,.08,2.3),.02)
for k in range(-3 if WIDE else 0,11 if WIDE else 8): box('drw',M['desk'],None,(-2.2+1.25*k,-1.16,-.75),(1.1,.05,.75),.04);sph('knb',M['lamp'],None,(-2.2+1.25*k,-1.22,-.75),(.05,.05,.05),seg=20)
for z in(1.55,): 
    box('shelf',M['desk'],None,(4.4,3.2,z+1.3),(2.6,.55,.09),.02)
random.seed(4)
x=3.3
for k in range(11):
    w=random.uniform(.12,.2);h=random.uniform(.5,.8);box('bk',random.choice([M['mug'],M['lamp'],M['cream'],M['hood'],M['bot'],M['pink']]),None,(x,3.15,2.9+h/2),(w,.4,h),.02);x+=w+.012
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
def hemi(n,m,p):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=36,ring_count=24,radius=1);o=bpy.context.object;import bmesh;bm_=bmesh.new();bm_.from_mesh(o.data);bmesh.ops.delete(bm_,geom=[v for v in bm_.verts if v.co.z<-.01],context='VERTS');bm_.to_mesh(o.data);bm_.free();smooth(o);return reg(o,n,m,p,(0,0,0))
class Patch:
    N=24;R=5
    def __init__(s,n,m,p):
        N,R=s.N,s.R;me=bpy.data.meshes.new(n);me.from_pydata([(0,0,0)]*((N+1)*(R+1)),[],[(r*(N+1)+c,r*(N+1)+c+1,(r+1)*(N+1)+c+1,(r+1)*(N+1)+c) for r in range(R) for c in range(N)]);s.o=bpy.data.objects.new(n,me);C.objects.link(s.o);s.o.parent=p;me.materials.append(m);smooth(s.o)
    def set(s,top,bot,w,cx,surf):
        co=[]
        for r in range(s.R+1):
            for c in range(s.N+1):
                u=-1+2*c/s.N;x=cx+w*u;z=top(u)+(bot(u)-top(u))*r/s.R;co+= [x,surf(x,z),z]
        s.o.data.vertices.foreach_set('co',co);s.o.data.update()
class Mouth:
    def __init__(s,p,surf,z0,w,k):
        s.f=surf;s.z0=z0;s.w=w;s.k=k;s.a=Patch('mi',M['mouth'],p);s.b=Patch('mtg',M['tongue'],p);s.c=Patch('mte',M['teeth'],p)
    def set(s,o,wd,sm):
        k=s.k;w=s.w*wd*(1+.22*max(0,sm))*(1-.18*(o>.02)*min(1,o));rt=lambda u:math.sqrt(max(0,1-u*u));cz=lambda u:s.z0+sm*.055*k*(u*u-.4)
        th=.009*k;T_=lambda u:cz(u)+(.028*k*o+th)*rt(u)**.6;B_=lambda u:cz(u)-(.135*k*o+th)*rt(u)**(.8)
        s.a.set(T_,B_,w,0,lambda x,z:s.f(x,z)-.006*k)
        v=o>.22;s.b.o.hide_render=s.c.o.hide_render=not v
        if v:
            w2=.62;s.b.set(lambda u:B_(u*w2)+.42*(T_(u*w2)-B_(u*w2))*rt(u),lambda u:B_(u*w2)+.004*k,w*w2,0,lambda x,z:s.f(x,z)-.012*k)
            w3=.8;s.c.set(lambda u:T_(u*w3)-.004*k,lambda u:max(T_(u*w3)-.036*k*min(1,o*1.6),B_(u*w3)),w*w3,0,lambda x,z:s.f(x,z)-.016*k)
eyes={}
for s in(-1,1):
    e=emp('eye',hd,(s*.215,-.46,.58));sph('ball',M['white'],e,(0,0,0),(.145,.1,.165));p=emp('pp',e,(0,0,0));sph('ir',M['iris'],p,(0,-.079,0),(.094,.03,.106));sph('pu',M['black'],p,(0,-.093,0),(.06,.024,.068));sph('hl',M['white'],p,(.03,-.114,.038),(.024,.01,.026));sph('hl2',M['white'],p,(-.03,-.112,-.036),(.012,.007,.013));le=emp('le',e,(0,0,0));le.scale=(.154,.112,.175);ld=hemi('lid',M['lid'],le);eyes[s]=(e,p,ld)
    tor('gl',M['specs'],hd,(s*.215,-.565,.58),.195,.02,(math.pi/2,0,0))
    cyl('gt',M['specs'],hd,(s*.505,-.29,.6),.016,.56,(math.pi/2,0,-s*.36))
    sph('ck',M['blush'],hd,(s*.4,-.385,.33),(.095,.05,.062),(0,0,s*.75))
cyl('gb',M['specs'],hd,(0,-.565,.6),.018,.08,(0,math.pi/2,0));sph('nose',M['nose'],hd,(0,-.61,.42),(.095,.09,.088))
brow={s:sph('brow',M['hair'],hd,(s*.215,-.54,.83),(.12,.035,.028)) for s in(-1,1)}
MMX=Mouth(hd,lambda x,z:-.55*math.sqrt(max(.05,1-(x/.6)**2-((z-.52)/.58)**2))-.004,.215,.135,1)
arm={}
def hand(s):
    H=emp('hand',None,(0,0,0));H.rotation_mode='QUATERNION';sph('palm',M['skin'],H,(0,0,.1),(.115,.085,.115))
    fs=[]
    for k in range(4):
        f=emp('fg',H,(-.078+.052*k,0,.17));sph('fg_',M['skin'],f,(0,0,.055),(.031,.034,.08),seg=20);fs.append(f)
    th=emp('th',H,(-s*.1,-.02,.09));th.rotation_euler=(.2,-s*.75,0);sph('th_',M['skin'],th,(0,0,.05),(.036,.036,.075),seg=20);return H,fs,th
def limb(n,m,r):
    o=cyl(n,m,None,(0,0,0),r,1,bev=0);return o
def setlimb(o,a,b):
    d=b-a;o.location=(a+b)/2;o.rotation_mode='QUATERNION';o.rotation_quaternion=d.to_track_quat('Z','Y');o.scale=(1,1,d.length)
for s in(-1,1):
    arm[s]=(limb('ua',M['hood'],.15),limb('fa',M['hood'],.135),sph('elb',M['hood'],None,(0,0,0),.15),sph('sho',M['hood'],None,(0,0,0),.17),hand(s),sph('cuff',M['hood2'],None,(0,0,0),(.15,.15,.15)))
# ---- BOT
BT=emp('bot',None,(-.38,-.45,0));bb=emp('bbody',BT,(0,0,.12))
box('bcube',M['bot'],bb,(0,0,.34),(.84,.66,.66),.15,seg=10)
legs=[box('leg',M['bot2'],BT,(x,y,.07),(.13,.13,.16),.045) for y in(-.17,.17) for x in(-.27,-.09,.09,.27)]
cyl('ant',M['metal'],bb,(0,0,.74),.016,.18);sph('antb',M['glow'],bb,(0,0,.86),.055)
be={}
for s in(-1,1):
    e=emp('be',bb,(s*.18,-.325,.4));box('bq',M['black'],e,(0,0,0),(.105,.05,.19),.024);h=emp('bh',e,(0,0,0));sph('h1',M['white'],h,(.012,-.026,.045),(.019,.006,.022));sph('h2',M['white'],h,(-.018,-.026,-.045),(.012,.007,.013));be[s]=(e,h)
    sph('bc',M['pink'],bb,(s*.305,-.322,.24),(.062,.02,.05))
MBT=Mouth(bb,lambda x,z:-.331,.235,.075,.55)
blid={}
for s in(-1,1): blid[s]=box('blid',M['bot'],be[s][0],(0,-.004,.15),(.135,.056,.12),.02)
for s in(-1,1): cyl('bolt',M['bot2'],bb,(s*.33,-.325,.58),.022,.02,(math.pi/2,0,0),bev=.004)
ba={s:emp('ba',bb,(s*.41,0,.32)) for s in(-1,1)}
for s in(-1,1): box('bar',M['bot2'],ba[s],(s*.1,0,0),(.24,.15,.15),.06)
PL=emp('plate',None,(-.38,-1.0,.0));box('pl',M['cream'],PL,(0,0,.085),(.5,.05,.17),.015,(-.25,0,0));txt('plt','Claude',M['ink'],PL,(0,-.032,.09),.115,(math.pi/2-.25,0,0))
# ---- props
M.update(red=mat('red','#e02c3c',.4,.4),gold=mat('gold','#ffb81f',.2,.9),steel=mat('steel','#3f5f96',.35,.6),steel2=mat('steel2','#7ba4e6',.3,.7),duck=mat('duck','#ffd021',.25,.9),beak=mat('beak','#ff7a1c',.3,.7),green=mat('green','#35e08a',em=4),
 tst=mat('tst','#ff8fa3',.25,.6),chr=mat('chr','#cfd6e0',.2,.9),slot=mat('slot','#1c1a22',.6,0),bread=mat('bread','#e9b872',.8,0),crust=mat('crust','#a8672e',.8,0),
 b0=mat('b0','#ffc83d',.4,.3),b1=mat('b1','#35c39a',.4,.3),b2=mat('b2','#ff5f6d',.4,.3),flame=mat('flame','#ff9a2e',em=12),btnb=mat('btnb','#2f6bff',.25,.8),btng=mat('btng','#2fbf6a',.25,.8))
def toast(n,p):
    e=emp(n,p,(0,0,0));box('c',M['crust'],e,(0,0,0),(.25,.05,.24),.05);box('b',M['bread'],e,(0,-.004,0),(.21,.052,.20),.04);return e
TS=emp('ts',None,(.5,-.42,0));box('tsb',M['tst'],TS,(0,0,.21),(.46,.32,.34),.07);box('tsc',M['chr'],TS,(0,0,.035),(.48,.34,.05),.015);box('tst_',M['chr'],TS,(0,0,.38),(.36,.2,.02),.008);box('tsl',M['slot'],TS,(0,0,.392),(.3,.09,.006),.002)
for q_ in(-1,1): sph('tse',M['black'],TS,(q_*.08,-.163,.25),(.022,.012,.035));sph('tsk',M['red'],TS,(q_*.14,-.16,.19),(.026,.01,.018))
box('tsm',M['black'],TS,(0,-.163,.18),(.06,.01,.014),.004);LV=box('tsv',M['chr'],TS,(.25,0,.28),(.05,.07,.03),.01)
TT=toast('tt',TS);FT_=[toast('ft',None) for _ in range(6)]
def bill(): return None
# rocket and coin
RK=emp('rk',None,(0,0,0));cyl('rkb',M['white'],RK,(0,0,.3),.1,.32,bev=.02);cyl('rkn',M['red'],RK,(0,0,.55),.1,.2,r2=.01);sph('rkw',M['btnb'],RK,(0,-.095,.36),(.045,.02,.045));RF=cyl('rkf',M['flame'],RK,(0,0,.05),.02,.2,r2=.075,bev=0)
for k in range(3): a=k*2.094+.5;box('rkx',M['red'],RK,(.12*math.cos(a),.12*math.sin(a),.18),(.1,.025,.16),.01,(0,0,a))
CN=emp('cn',None,(0,0,0));cyl('cn1',M['gold'],CN,(0,0,0),.13,.035,(math.pi/2,0,0));txt('cn2','$',M['crust'],CN,(0,-.02,0),.17)
# button (blue / green)
BU=emp('bu',None,(.48,-.5,0));box('bub',M['cream'],BU,(0,0,.05),(.42,.36,.1),.04);BB=sph('bb',M['btnb'],BU,(0,0,.1),(.15,.13,.1));BG_=sph('bg',M['btng'],BU,(0,0,.1),(.15,.13,.1))
# notebook
NB=emp('nb',None,(.48,-.5,0));box('nb1',M['btnb'],NB,(0,.02,.27),(.42,.05,.54),.015);box('nb2',M['white'],NB,(.01,-.008,.27),(.38,.03,.5),.006);txt('nb3','CLAUDE\n.md',M['ink'],NB,(0,-.026,.37),.085)
for k in range(3): box('nbl',M['steel2'],NB,(0,-.025,.23-.06*k),(.27,.004,.014),.002)
# blocks
BK=[]
for k,c in enumerate('APP'[::-1]): e=emp('bk',None,(0,0,0));box('bk',M[f'b{k}'],e,(0,0,0),(.24,.24,.24),.035);txt('bkt',c,M['white'],e,(0,-.123,0),.16);BK.append(e)
# database drum
DB=emp('db',None,(.52,-.35,0))
for k in range(3): cyl('dbc',M['steel'],DB,(0,0,.1+k*.19),.27,.165,bev=.025);sph('dbl',M['green'],DB,(.17,-.215,.1+k*.19),.018)
for k in range(2): cyl('dbg',M['steel2'],DB,(0,0,.195+k*.19),.245,.05)
txt('dbt','ORDERS',M['white'],DB,(-.03,-.28,.48),.095)
PLK=emp('plk',DB,(0,-.36,.22));box('plb',M['gold'],PLK,(0,0,0),(.26,.09,.2),.035);PSH=emp('psh',PLK,(0,0,.1));tor('pls',M['chr'],PSH,(0,0,.03),.075,.02,(math.pi/2,0,0));sph('plh',M['ink'],PLK,(0,-.047,.01),(.02,.006,.02));box('plh2',M['ink'],PLK,(0,-.047,-.03),(.014,.008,.05),.002)
# duck
DK=emp('duck',None,(0,0,0));sph('dkb',M['duck'],DK,(0,.02,.13),(.2,.22,.145));sph('dkt',M['duck'],DK,(0,.22,.2),(.07,.1,.06),(-.6,0,0))
DH=emp('dkh',DK,(0,-.07,.33));sph('dkhd',M['duck'],DH,(0,0,0),.135);sph('dktf',M['duck'],DH,(0,.02,.14),(.03,.03,.05),(-.5,0,0));sph('bk1',M['beak'],DH,(0,-.15,-.03),(.075,.075,.02));bk2=sph('bk2',M['beak'],DH,(0,-.135,-.055),(.055,.055,.014))
for s in(-1,1): box('dg',M['black'],DH,(s*.062,-.125,.035),(.105,.03,.07),.014)
box('dgb',M['black'],DH,(0,-.125,.057),(.2,.02,.02),.005)
WG={s:sph('wg',M['duck'],DK,(s*.19,.0,.13),(.05,.13,.085),(0,0,s*-.3)) for s in(-1,1)}
CR=emp('cr',DH,(0,.01,.13));cyl('crb',M['gold'],CR,(0,0,.02),.1,.06,bev=.005)
for k in range(5): a=k*1.2566-1.571;cyl('crp',M['gold'],CR,(.085*math.cos(a),.085*math.sin(a),.08),.032,.1,r2=.004,bev=0);sph('crj',M['red'],CR,(.088*math.cos(a),.088*math.sin(a),.135),.014,seg=16)
KY=emp('ky',DH,(0,-.21,-.045));tor('ky1',M['gold'],KY,(-.13,0,0),.05,.017,(math.pi/2,0,0));cyl('ky2',M['gold'],KY,(.03,0,0),.016,.24,(0,math.pi/2,0),bev=.002)
for q_ in(.09,.135): box('ky3',M['gold'],KY,(q_,0,-.035),(.022,.02,.06),.003)
PG=emp('pg',DK,(0,-.29,.12));box('pgb',M['white'],PG,(0,0,0),(.38,.012,.24),.006);txt('pgt','ALL\nORDERS',M['ink'],PG,(0,-.009,0),.075);PG.rotation_euler=(-.2,0,0)
CD=emp('cd',DH,(0,-.23,-.045));box('cd1',M['btnb'],CD,(0,0,0),(.26,.012,.16),.012);box('cd2',M['gold'],CD,(-.07,-.008,.02),(.045,.004,.035),.003);txt('cd3','PAID',M['white'],CD,(.045,-.009,-.03),.05)
# sign
SG=emp('sign',bb,(0,-.06,1.03));box('sgb',M['cream'],SG,(0,0,0),(1.02,.04,.33),.03);SGT=txt('sgt','X',M['ink'],SG,(0,-.026,0),.135)
ZZ=[txt('zz','Z',M['white'],None,(0,0,0),.16) for _ in range(3)]
MAXO=[MX]+[o for s_ in(-1,1) for o in [arm[s_][k] for k in(0,1,2,3,5)]+[arm[s_][4][0]]]
def show(o,v):
    for c in [o]+list(o.children_recursive): c.hide_render=not v
ID={l['id']:k for k,l in enumerate(LN)}
def WS(n,w,k=0): return [x[1] for x in LN[ID[n]]['words'] if x[0].lower().strip('.,!?')==w][k]
if WIDE:   # extra set dressing for the horizontal cut
    M.update(p1=mat('p1','#ff8a5c',.6,.1),p2=mat('p2','#ffd36e',.6,.1),p3=mat('p3','#4b5fd0',.6,.1),p4=mat('p4','#2f2a55',.6,.1))
    for x_,z_,bgc,cc in((-3.55,2.75,'p4','p1'),(-4.75,2.45,'p1','p2')):
        PF=emp('pf',None,(x_,3.45,z_));box('pf1',M['cream'],PF,(0,0,0),(.98,.08,1.28),.03);box('pf2',M[bgc],PF,(0,-.045,0),(.84,.01,1.14),.004)
        cyl('pf3',M[cc],PF,(.1,-.055,.18),.2,.01,(math.pi/2,0,0),bev=0)
        for k,c_ in enumerate(('p3','p2') if bgc=='p4' else ('p4','p3')): box('pf4',M[c_],PF,(0,-.056-.004*k,-.33-.12*k),(.84,.006,.24-.05*k),.003)
    for k in range(9):
        x_=-2.96-k*.36;z_=3.62-.16*(1-(((k+3)%4)-2)**2/4);sph('led',M['led'],None,(x_,3.2,z_),(.04,.04,.05),seg=16)
        x2=x_+.36;z2=3.62-.16*(1-(((k+2)%4)-2)**2/4) if k else 3.62-.16*(1-(0-2)**2/4);d_=V((x2-x_,0,z2-z_));o_=cyl('w_',M['wire'],None,(x_+.18,3.2,(z_+z2)/2+.03),.008,d_.length,bev=0);o_.rotation_euler=(0,math.atan2(d_.x,d_.z),0)
    BKS=emp('bks',None,(-2.25,.45,0))
    for k,(c_,w_) in enumerate((('p3',.62),('p1',.56),('cream',.6),('b1',.5))): box('bk2',M[c_],BKS,(.03*(-1)**k,0,.05+.095*k),(w_,.42,.085),.02,(0,0,.12*(-1)**k))
    cyl('pen',M['mug'],BKS,(-.75,-.1,.14),.12,.28)
    for k,c_ in enumerate(('p2','red','b1')): cyl('pen2',M[c_],BKS,(-.75+.04*(k-1),-.1,.33),.018,.36,(.12*(k-1),.15*(k-1),0),bev=.003)
# ---- MONITOR set
MO=emp('mon',None,(4.3,.55,0));box('mf',M['metal'],MO,(0,0,1.36),(1.78,.12,1.78),.06);cyl('ms',M['metal'],MO,(0,.1,.25),.07,.5);cyl('mb',M['metal'],MO,(0,.05,.03),.4,.06)
for a_,b_,c_,d_ in((0,.86,1.7,.03),(0,-.86,1.7,.03),(.86,0,.03,1.7),(-.86,0,.03,1.7)): box('strip',M['strip'],MO,(a_,.14,1.36+b_),(c_,.03,d_),0)
bpy.ops.mesh.primitive_plane_add(size=1.64);scr=reg(bpy.context.object,'scr',None,MO,(0,-.066,1.36),(math.pi/2,0,0))
sm=bpy.data.materials.new('scr');sm.use_nodes=True;nt=sm.node_tree;nt.nodes.clear();em=nt.nodes.new('ShaderNodeEmission');ou=nt.nodes.new('ShaderNodeOutputMaterial');em.inputs[0].default_value=lin('#4a4f86');em.inputs[1].default_value=.7;nt.links.new(em.outputs[0],ou.inputs[0]);scr.data.materials.append(sm);scr.is_holdout=True
KB=emp('kb',None,(4.3,-.55,0));box('kb1',M['metal'],KB,(0,0,.03),(1.25,.42,.05),.02,(.05,0,0))
for r_ in range(4):
    for c_ in range(12): box('key',M['cream'] if (r_,c_) not in((0,0),(2,11),(3,5)) else M['bot'],KB,(-.55+.1*c_,.14-.095*r_,.065+.005*(1.5-r_)),(.082,.078,.03),.01,seg=2)
box('mpad',M['ink'],None,(5.25,-.55,.012),(.5,.5,.02),.01);MSE=sph('ms_',M['white'],None,(5.25,-.55,.05),(.085,.13,.05));MSP=bpy.data.objects.get('mpad') or [o for o in bpy.data.objects if o.name.startswith('mpad')][0]
for k,(c_,x_,z_) in enumerate((('b0',3.05,1.75),('pink',3.12,1.38),('b1',5.5,1.7))): box('stk',M[c_],None,(x_,3.47,z_+.4),(.3,.02,.3),.004,(0,.08*(k-1),0))
# ---- lights
def area(n,loc,tgt,sz):
    d=bpy.data.lights.new(n,'AREA');d.size=sz;o=bpy.data.objects.new(n,d);C.objects.link(o);o.location=loc;o.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler();return d
LT=dict(key=area('key',(-2.6,-2.6,3.2),(0,.6,.8),1.3),rim=area('rim',(2.6,2.9,3.0),(0,1.2,1.2),1.2),rimb=area('rimb',(-2.4,3.0,2.6),(0,1.2,1.1),1.2),fill=area('fill',(2.4,-3,1.6),(0,.5,.8),2.5),wl=area('wl',(-.6,2.2,4.4),(-.4,3.6,2),1.5),k2=area('k2',(2.6,-2.6,2.6),(4.3,-.5,.4),1.4),w2=area('w2',(4.6,1.8,4),(4.4,3.6,2),1.5))
#            key              rim              rimb             fill            wall            world        led lamp window
MD=dict(
 o =(('#ffb890',95),('#ff3a4a',230),('#5a4cff',190),('#6a6cff',45),('#5a4cff',60),('#26255a',.3),13,16,1.0),
 c1=(('#ffe2b8',210),('#ffd09a',150),('#9cc8ff',170),('#cfe0ff',75),('#ffe6c8',95),('#8fa6d8',.55),2,2,1.7),
 c2=(('#fff0d8',215),('#ffe0b0',140),('#a8d4ff',160),('#dbe8ff',80),('#fff0dc',95),('#9db4e0',.6),2,1,1.8),
 c3=(('#fff6ea',230),('#fff0d0',150),('#b8dcff',170),('#e0ecff',85),('#f4f6ff',100),('#a8c0ec',.62),2,1,1.9),
 c4=(('#ffdca0',215),('#ffb860',190),('#9cb4ff',130),('#d8d0ff',65),('#ffd8a0',95),('#9a98cc',.5),4,4,1.6),
 c5=(('#ffb070',200),('#ff6a50',230),('#b06cff',160),('#c08cff',60),('#ff9a78',90),('#6a4a8c',.45),9,10,1.4),
 c6=(('#ffc898',165),('#ff5f8a',190),('#5a6cff',190),('#8080ff',50),('#7a62ff',80),('#33307a',.38),12,14,1.1),
 c7=(('#ffce9c',135),('#4f8cff',190),('#4a5cff',190),('#5a78ff',45),('#4a5ce0',65),('#1f2a60',.33),13,15,1.0),
 d =(('#ffd8c0',200),('#ff9fb0',190),('#8ab0ff',170),('#e0c8ff',70),('#ffc8c0',95),('#8a8cc8',.52),4,4,1.6))
CHS=[('o',0),('c3',LN[ID['r1']]['t0']),('c4',LN[ID['r4']]['t0']),('c2',LN[ID['y1']]['t0'])]
IM={k:bpy.data.images.load(S+f'w/win_{k}.png') for k in MD}
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;bg=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND')
def emis(m,v): next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED').inputs['Emission Strength'].default_value=v
LS=[None]
def light(t):
    j=max(k for k,(n,a) in enumerate(CHS) if t>=a-1e-6);n,a=CHS[j];p=CHS[j-1][0] if j else n;x=ease((t-a-.1)/1.1) if j and n not in('c3','c4') else 1
    key=(n,p,round(x,3))
    if n=='o': key+=(round(t,2),)
    if key==LS[0]: return
    LS[0]=key;A,B=MD[p],MD[n];mx=lambda q:[(1-x)*c+x*d for c,d in zip(lin(A[q][0])[:3],lin(B[q][0])[:3])]+[1]
    for q,k_ in enumerate(('key','rim','rimb','fill','wl')): LT[k_].color=mx(q)[:3];LT[k_].energy=(1-x)*A[q][1]+x*B[q][1]
    if n=='o': LT['rim'].energy=230*(.35+.65*abs(math.sin(t*3.4)))
    LT['k2'].color=mx(0)[:3];LT['k2'].energy=.42*((1-x)*A[0][1]+x*B[0][1]);LT['w2'].color=mx(4)[:3];LT['w2'].energy=LT['wl'].energy
    bg.inputs[0].default_value=mx(5);bg.inputs[1].default_value=(1-x)*A[5][1]+x*B[5][1]
    emis(M['led'],(1-x)*A[6]+x*B[6]);emis(M['bulb'],(1-x)*A[7]+x*B[7]);emis(M['strip'],2+.35*((1-x)*A[6]+x*B[6]));we.inputs[1].default_value=(1-x)*A[8]+x*B[8]
    if wa.image!=IM[p]: wa.image=IM[p]
    if wb.image!=IM[n]: wb.image=IM[n]
    wx.inputs[0].default_value=x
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
    for j in range(100):
        c=(1.1 if sp=='max' else 2.0)+j*2.7+.7*math.sin(j*5.1);k=max(k,1-abs(t-c)/.1)
    return max(0,k)
def ease(u): u=min(1,max(0,u));return u*u*(3-2*u)
def pop(u): u=min(1,max(0,u));return 1+2.2*(u-1)**3+1.2*(u-1)**2
def lp_(a,b,x): return a+(b-a)*x
#  id : (smile, surprise, anger, sleepy, gesture)
EX=dict(q1=(-1,1,0,0,'head'),q3=(-.4,.7,0,0,'talk'),q4=(-.8,1,0,0,'rest'),r1m=(-.6,.8,.3,0,'talk'),r3=(1,.6,0,0,'cheer'),y1=(.5,.2,0,0,'talk'))
SIGN=dict(q5=('EVERY MESSAGE','every'),y2=('CLEAR FIRST','not'))
YAW=dict(q4=.3)
SHT=[]   # the old chat as a paper tower
for k in range(30):
    e=emp('sht',None,(0,0,0));box('sh1',M['cream' if k%5 else 'lamp'],e,(0,0,0),(.52,.42,.042),.008,seg=2);box('sh2',M['steel2'],e,(-.04,-.212,0),(.3+.1*math.sin(k*2.3),.004,.008),0);SHT.append(e)
BUB=emp('bub',None,(0,0,0));box('bu1',M['btnb'],BUB,(0,0,.13),(.5,.1,.22),.08);txt('bu2','thanks!',M['white'],BUB,(0,-.054,.13),.12)
def tower_(t):
    for e in SHT+[BUB]: show(e,False)
    q3=LN[ID['q3']]['t0'];q4=LN[ID['q4']]['t0'];r3=LN[ID['r3']]['t0']
    if not(q3-.1<=t<LN[ID['r1']]['t0'] or r3-.1<=t<LN[ID['r4']]['t0']): return
    n=0;pf=r3+.42
    for k,e in enumerate(SHT):
        a0=-9 if k<7 else q4+.1+.075*(k-7)
        if t<a0: continue
        r_=(.06*math.sin(k*1.9),.05*math.sin(k*2.7),.13*math.sin(k*3.1)-.12);z0=.025+.0445*k;v=min(1,(t-a0)/.16);x=V((.46+r_[0]+1.1*(1-ease(v)),-.38+r_[1],z0));sc_=1;ry=.012*k*math.sin(t*4)*.25;x.x+=.0011*k*k*math.sin(t*4)*.25
        w=t-pf-.012*(29-k)
        if t>r3-.1 and w>0:
            if w>.55: continue
            a=k*2.4;x+=V((1.1*math.cos(a)*w,-.5*abs(math.sin(a))*w,3.4*w-2.2*w*w));sc_=max(.01,1-w/.55);ry=6*w*math.cos(a)
        show(e,True);e.location=x;e.rotation_euler=(0,ry,r_[2]+(4*w if w>0 and t>r3-.1 else 0));e.scale=(sc_,)*3;n=k+1
    b0=WS('q3','thanks')-.12
    if b0<t<q4+2.6:
        v=min(1,(t-b0)/.2);show(BUB,True);BUB.location=(.46,-.42,.02+.0445*n+.6*(1-ease(v))**2);BUB.rotation_euler=(0,.06*math.sin(t*6),-.1);BUB.scale=(1,1,1-.2*math.sin(min(1,max(0,(t-b0-.18)/.2))*math.pi))
def pose(f):
    t=f/FPS;i=max([k for k,l in enumerate(LN) if l['t0']-(.06 if l['sp']!='none' else 0)<=t] or [0]);l=LN[i];d_=l['id'];u=t-l['t0'];D=(LN[i+1]['t0'] if i+1<len(LN) else tl['dur'])-l['t0'];sh=l['shot'];q=u/D;S_=sh[0]=='s'
    light(t);talk=u<l['t1']-l['t0'];mt_=l['sp']=='max' and talk;bt_=l['sp']=='bot' and talk;two=sh in('two','wide')
    # Max
    o,wd=mouth('max',t);a=1 if mt_ else 0;sm_,sup,ang,slp,ges=EX.get(d_,(.2,0,0,0,'rest'))
    body.scale=(1,1,1+.012*math.sin(t*2.4)+.02*a*abs(math.sin(t*5)));body.location=(0,-.05*a,0)
    prop_right=d_ in('q3','q4','r3','a1','a3','b3','b6','c1','e1','f2','f5','h4','o1')
    lk=(0,0)
    if two: lk=(.5,-.35) if prop_right and not(l['sp']=='bot' and u<.8) else (-.5,-.3)
    if sh=='bot': lk=(-.5,-.2)
    if d_ in('e2','f1'): lk=(0,.9)
    if d_ in('ch1','ch2','ch3','ch4','ch5','ch6','ch7','dawn'): lk=(-.6,.1)
    trem=.03*math.sin(t*38)*(d_ in('q1','o1','c2'))
    hd.rotation_euler=(.05*math.sin(t*4.3)*a+(.1 if sh=='two' else 0)+(-.1 if sup>.5 else 0)+(.10*slp)+(-.14 if d_ in('e2','f1') else 0),.06*math.sin(t*2.1+i)+(.14 if d_ in('b1','e5','h1','d1') else 0)+trem,(-.22 if two and not prop_right else 0)+.09*math.sin(t*1.7+i)*(1+a)+(.2*math.sin(t*9)*ease(u*4) if d_=='c2' else 0))
    k=max(bl('max',t),0)
    for s in(-1,1):
        e,p,ld=eyes[s];e.scale=(1+.06*sup,1,1+.1*sup);p.rotation_euler=(lk[1]*.55,0,lk[0]*.75);p.scale=(1-.14*sup,1,1-.14*sup)
        op=-62+18*min(1,ang)+22*max(0,sm_)*.6+slp*62-12*sup;ld.rotation_euler=(math.radians(lp_(op,72,k)),0,0);ld.parent.rotation_euler=(0,s*(.32*ang),0)
        brow[s].location=(s*.215,-.545,.84+.075*sup-.045*ang+.02*a*math.sin(t*6)-.02*slp+(.05 if d_ in('e5','h1') and s>0 else 0));brow[s].rotation_euler=(0,s*(.42*ang-.25*(sup if sm_<0 else 0)-.1*max(0,sm_)),0)
    MMX.set(min(1,o*1.05),wd,sm_*(1-.35*o))
    # arms
    B=V((.12,1.55,0));bob=.05*math.sin(t*7)*a
    for s in(-1,1):
        sho=B+V((s*.55,0,.42));rest=V((s*.5+.12,.78,.12));g=rest;ee=ease(u/.25);curl=.5;up=0
        if ges=='talk': g=rest.lerp(V((s*.78+.12,.95,.62+bob*1.5+.03*math.sin(t*5+s*2))),ee);curl=.15
        if ges=='cheer': g=rest.lerp(V((s*.82+.12,1.12,1.12+.09*math.sin(t*10+s))),ee);curl=.05
        if ges=='head': g=rest.lerp(V((s*.63+.12+trem*.5,1.12,1.42)),1);curl=.3
        if ges=='one' and s>0: g=rest.lerp(V((.62,.35,.62)),ease((t-WS('c1','just'))/.9));curl=.6
        if ges=='wave' and s>0: g=rest.lerp(V((.95+.12*math.sin(t*13),1.1,1.35)),ee);curl=0
        if ges=='point' and s>0:
            w0=WS('h5','you') if d_=='h5' else l['t0']+.2;g=rest.lerp(V((.55,.55,.85)) if d_=='h5' else V((.6,.5,.62)),ease((t-w0)/.25));curl=.9
        mid=(sho+g)/2+V((s*(.2 if ges!='head' else .42),.05,-.18));ua,fa,el,so,(H,fs,th),cu=arm[s];setlimb(ua,sho,mid);setlimb(fa,mid,g);el.location=mid;so.location=sho;d=(g-mid).normalized();H.location=g;H.rotation_quaternion=d.to_track_quat('Z','Y');cu.location=g
        for n_,fg in enumerate(fs): c_=curl+.12*math.sin(t*3+n_)*a;c_=0 if ges=='point' and n_==1 else c_;fg.rotation_euler=(1.7*c_,(n_-1.5)*.13*(1-curl),0)
    # Bot
    side=1 if not S_ or WIDE else (-1 if SC_SIDE.get(sh) else 1)
    if S_: BT.location=(4.3-.42*side,-1.0,0);BT.scale=(.72,)*3;BT.rotation_euler=(0,0,.3*side)
    else: BT.location=(-.38,-.45,0);BT.scale=(1,)*3;BT.rotation_euler=(0,0,.0)
    show(PL,not S_)
    if WIDE:
        show(MO,S_);show(KB,S_);MSE.hide_render=MSP.hide_render=not S_
        [show(o_,not S_) for o_ in MAXO]
        if S_: BT.location=(2.62,-.25,0);BT.scale=(.98,)*3;BT.rotation_euler=(0,0,.32)
    a=1 if bt_ else 0;o,wd=mouth('bot',t);hop=0;hp=d_ in('r3','y2','a2','a1','e1','h4','f5','b2','c1','h5','s_recap') or sh=='s_recap'
    if d_ in('f5','h4'): v=u-.5;hop=.16*abs(math.sin(v/.4*math.pi))*(0<v<.8)
    if d_=='h5': v=t-l['t1']-.15;hop=.16*abs(math.sin(v/.4*math.pi))*(0<v<1.2)
    if d_=='a2': hop=.1*abs(math.sin(u*6))*(u<1.05)
    sq=1+.035*math.sin(t*11)*a+.015*math.sin(t*3);bb.location=(0,0,.12+hop);bb.scale=(1/math.sqrt(sq),1/math.sqrt(sq),sq)
    for g in legs:g.location.z=.07+hop
    yaw=.0
    if two: yaw=.42 if prop_right or d_.startswith('ch') else 0
    yaw=YAW.get(d_,yaw)
    if S_: yaw=(.05+.5*max(0,math.sin(u*1.1-.6)))*side
    bb.rotation_euler=(.05*math.sin(t*5)*a,.06*math.sin(t*3.2)*(.4+a)+(.1 if d_=='b2' else 0),yaw+.05*math.sin(t*1.9))
    k=bl('bot',t);sus={'q2':.7,'q4':.35,'q5':.2,'a3':.4,'c3':.55,'e6':.4,'g2':.35,'g6':.2,'f2':.35}.get(d_,0)
    for s in(-1,1):
        e,h=be[s];kk=k if not(d_=='g6' and s>0 and u>.35) else 1;e.scale=(1,1,(1+.08*hp));h.location=((.014*side if S_ or two else 0),0,(.012 if S_ or two else 0));blid[s].location=(0,-.004,.158-.105*sus-.115*kk*(1-.6*sus));blid[s].rotation_euler=(0,s*.22*sus*(1 if d_!='c3' else -1),0);h.hide_render=kk>.7
        for c_ in h.children: c_.hide_render=kk>.7
        r=.25*math.sin(t*4+s)*.4
        if a: r=.45*math.sin(t*6+s*1.2)
        if hop>0 and d_!='a2': r=.9+.4*math.sin(t*12)
        if S_ and s*side>0: r=.95+.18*math.sin(t*6)
        if d_ in SIGN and u>.3: r=1.0+.1*math.sin(t*10+s)
        if d_=='b2': r=(1.1+.4*math.sin(t*16)) if s>0 else 1
        ba[s].rotation_euler=(0,-s*r,0)
    MBT.set(o,wd,(.9 if hp else .45) if sus<.5 else -.3)
    emis(M['glow'],5+ (6*abs(math.sin(t*3.4)) if t<LN[ID['r1']]['t0'] else 0))
    # sign
    sg=SIGN.get(d_);show(SG,bool(sg))
    if sg:
        if SGT.data.body!=sg[0]: SGT.data.body=sg[0];SGT.data.size=.135 if len(sg[0])<12 else .118
        a0=WS(d_,sg[1])-.15;SG.scale=(max(.01,.88*pop((t-a0)/.25)) if t>a0 else .001,)*3;SG.rotation_euler=(0,.05*math.sin(t*6),0)
    # props
    for x in [TS,RK,CN,BU,NB,DB,DK,CR,KY,PG,CD]+BK+FT_+ZZ: show(x,False)
    def duck(loc,yaw,sc_=1,walk=0,**kw):
        for x in [DK]: show(x,True)
        show(CR,kw.get('crown',False));show(KY,kw.get('key',False));show(PG,kw.get('page',False));show(CD,kw.get('card',False))
        w_=abs(math.sin(t*9))*walk;DK.location=V(loc)+V((0,0,.05*w_));DK.scale=(sc_,)*3;DK.rotation_euler=(0,.1*math.sin(t*9)*walk+.03*math.sin(t*2.6),yaw);DH.rotation_euler=(.08*math.sin(t*1.7)+.1*walk*math.sin(t*9),0,.18*math.sin(t*1.3));qk=kw.get('quack',0);bk2.location.z=-.055-.03*qk
        for s in(-1,1): WG[s].rotation_euler=(0,s*(.1+.7*kw.get('flap',0)*abs(math.sin(t*18))),s*-.3)
    def toaster(loc=(.5,-.42,0),pops=()):
        show(TS,True);TS.location=loc;TS.rotation_euler=(0,.02*math.sin(t*3),-.14);z=min([t-e for e in pops if t>=e] or [9]);TS.scale=(1,1,1-.12*math.sin(min(1,z/.2)*math.pi));up=z<9;LV.location=(.25,0,.28 if up else .17);k_=min(1,z/.16) if up else 0;TT.location=(0,0,.37+(.13+.26*max(0,math.sin(min(1,z/.45)*math.pi)))*k_);TT.rotation_euler=(0,.22*math.sin(min(1,z/.45)*math.pi*2)*up,0)
    def tower(fall=None):
        for n_,e in enumerate(BK):
            show(e,True);x0=V((.5,-.45,.125+.243*n_));r0=(0,0,(-.12,.1,-.05)[n_]-.1)
            if fall is not None and t>fall:
                v=t-fall;z=max(.125,x0.z-.5*7*max(0,v-.12*(2-n_)*.3)**2) if n_ else x0.z;k_=min(1,v/.45);e.location=(x0.x+(0,.10,-.14)[n_]*k_*1.2,x0.y-(0,.24,.30)[n_]*k_,z);e.rotation_euler=((0,1.4,-1.5)[n_]*k_,(0,.35,.9)[n_]*k_,r0[2]+(.12,.5,-.7)[n_]*k_)
            else: e.location=x0;e.rotation_euler=(0,.02*math.sin(t*5+n_)*(n_),r0[2])
    hm=hd.matrix_basis;top=MX.matrix_basis@V((0,0,.78))
    def onhead(**kw):
        p=B+V((0,-.02,.78))+hd.rotation_euler.to_matrix()@V((.02,-.12,1.4));duck(p,-.12+.1*math.sin(t*1.1),.86,**kw)
    if d_=='o1':
        toaster((.56,-.38,0),[l['t0']+.15+.62*k_ for k_ in range(9)]);duck((.12,-.98,0),.35,.92,crown=True,quack=abs(math.sin(t*9))*(u>3.6),flap=u>3.6)
        for n_,e in enumerate(FT_):
            a0=l['t0']+.2+.62*n_;v=t-a0
            if v>0: show(e,True);X=(.95,.05,1.05,.75,-.05,1.0)[n_];Yy=(-.75,-.62,-.35,-.9,-.85,-.95)[n_];T_=.75;v_=min(v,T_)/T_;e.location=(lp_(.56,X,v_),lp_(-.38,Yy,v_),lp_(.45,.03+.05*(n_==5),v_)+1.5*4*v_*(1-v_)*.55);e.rotation_euler=(lp_(0,math.pi/2,v_)+6.28*(1-v_)*0,4*v_*(1-v_),.6*n_)
    if d_=='o4':
        toaster((.56,-.38,0));show(TT,True);duck((.12,-.98,0),.35,.92,crown=True)
        for n_,e in enumerate(FT_): show(e,True);e.location=((.95,.05,1.05,.75,-.05,1.0)[n_],(-.75,-.62,-.35,-.9,-.85,-.95)[n_],.03+.05*(n_==5));e.rotation_euler=(math.pi/2,0,.6*n_)
    if d_=='a1':
        toaster((.42,-.35,0),[WS('a1','toast')]);c0=WS('a1','coin')-.1
        if t>c0: v=t-c0;show(CN,True);CN.location=(.18,-.72,.16+.55*math.sin(min(1,v/.5)*math.pi)*(v<.5));CN.rotation_euler=(0,0,v*14*(v<.5));CN.scale=(min(1,v/.1+.01),)*3
        r0=WS('a1','rocket')-.12
        if t>r0: v=t-r0;show(RK,True);z=max(0,v-.32);RK.location=(.36,-1.02,3.2*z*z);RK.scale=(max(.01,pop(v/.25)),)*3;RK.rotation_euler=(0,.05*math.sin(t*40),0);RF.hide_render=v<.25;RF.scale=(1,1,1+.3*math.sin(t*60))
    if d_=='a3':
        toaster((.42,-.35,0));show(CN,True);CN.location=(.18,-.72,.16);CN.scale=(1,)*3;CN.rotation_euler=(0,0,0);show(RK,True);RF.hide_render=True;v=u;zz=max(0,1.6-3.4*v*v);RK.scale=(.72,)*3;RK.location=(-.0,-1.22,.08+zz if zz==0 else zz);RK.rotation_euler=(0,1.5 if zz==0 else 2.6,.3)
    if d_ in('b3','b6'):
        if d_=='b3': show(BU,True);g0=WS('b3','wrote');show(BB,t<g0);show(BG_,t>=g0);k_=1-.35*math.exp(-abs(t-g0)*9);BB.scale=(.15,.13,.1*k_);BG_.scale=BB.scale;BU.scale=(1.1,)*3;BU.rotation_euler=(0,0,-.12)
        else: show(NB,True);v=pop(u/.3);NB.scale=(max(.01,v*1.05),)*3;NB.rotation_euler=(-.12,.03*math.sin(t*2),-.14)
    if d_ in('c1',): tower(l['t1']-.18)
    if d_=='ch3': tower()
    if d_ in('e1',): z=ease(u/1.5);duck((lp_(1.35,.52,z),lp_(-.35,-.62,z),0),lp_(-1.2,-.1,ease((u-1.1)/.4)),1.05,walk=1 if u<1.5 else 0,key=False,quack=abs(math.sin(t*9))*(u>1.5))
    if d_=='e2': onhead(key=True)
    if d_=='e5': onhead(quack=0)
    if d_=='f1': onhead(page=True)
    if d_=='f2': show(DB,True);show(PLK,False);j_=abs(math.sin(u*5))*.06*(u>1.6);duck((.52,-.35,.57+j_),-.15,.9,quack=abs(math.sin(t*9))*(u>2.5))
    if d_=='f5':
        show(DB,True);show(PLK,True);v=t-WS('f5','bye');PLK.scale=(max(.01,pop(v/.25)),)*3;PSH.location.z=.1-.0+.05*(1-ease((v-.15)/.15));duck((.62+.75*max(0,u-.15),-.85,0),1.45,.85,walk=1)
    if d_=='h4': toaster((.72,-.3,0),[WS('h4','paying')+.1]);z=ease(u/.8);duck((lp_(1.2,.35,z),-.72,0),lp_(-1.2,-.1,ease((u-.6)/.3)),1.0,walk=1 if u<.8 else 0,card=True,flap=t>WS('h4','paying'))
    if d_=='h5': onhead(crown=False,quack=abs(math.sin(t*9))*(t>l['t1']+.2),flap=t>l['t1']+.2)
    if d_ in('g5','ch7'):
        for n_,e in enumerate(ZZ): v=(u*.7+n_/3)%1;show(e,True);p=B+V((.55,-.4,2.0));e.location=p+V((.25*v+.05*math.sin(v*6),0,.6*v));e.scale=(.4+.9*v*(1 if v<.85 else (1-v)/.15),)*3;e.rotation_euler=(math.pi/2,.2,0)
    tower_(t)
    # Camera
    P=q;hdk=d_ in('e2','e5','f1','h5')
    if sh=='max':
        sg=1 if i%2==0 else -1;push=ease(P)
        c=V((.12+sg*(.3-.2*P),-2.35+.35*push,1.18));g=V((.12,1.55,1.22));f_=38;fd=V((.12,1.05,1.3))
        if hdk: c=V((.12+sg*(.26-.16*P),-2.75+.3*push,1.35));g=V((.12,1.5,1.52));f_=37
        if d_=='c2': c.y+=.45*ease(u/.4);c.x+=.02*math.sin(t*31);c.z+=.02*math.sin(t*27)
    elif sh=='bot':
        c=V((-.02-.25*P,-3.05+.3*P,.62));g=V((-.38,-.45,.68));f_=43;fd=V((-.38,-.8,.4))
        if d_=='o2': c=V((-.38,-3.0+.9*ease(u/.9),.55))
    elif sh=='two':
        c=V((-.75+.35*P,-3.6+.25*P,1.25));g=V((.0,.9,.92));f_=33;fd=V((-.1,.1,.6))
    elif sh=='wide':
        if d_=='o1': c=V((.95-.5*P,-4.3+.5*ease(P),1.15));g=V((.12,.8,.95));f_=36;fd=V((.1,-.2,.6))
        else: c=V((-.15+.45*P,-5.0+.35*P,1.75-.1*P));g=V((-.22,1.2,1.5));f_=40;fd=V((0,.5,1))
    else:
        c=V((4.3+(.28 if side>0 else -.28),-4.6,1.16));g=V((4.3,.4,1.0));f_=43.5;fd=V((4.2,.25,1.2))
    if d_=='q1': c.y+=.55*ease(u/.35)-.2+(.35 if t>WS('q1',"it's")-.05 else 0);c.x+=.02*math.sin(t*31)*(u<.9)
    if d_=='q4' and t>WS('q4','to')-.05: c=V((-.62,-3.0,1.75));g=V((.16,.6,1.12));f_=33
    if sh=='two': g.x+=.14
    if sh=='two' and d_!='q4': g.z+=.06
    if d_=='q4': g.z+=.12
    if d_=='q5' and t>WS(d_,'long')-.06: show(SG,False);f_=54;g=V((-.36,-.45,.66));c.x+=.35
    if WIDE:
        if S_: k_=(SS.index(sh)%3-1)*.2;c=V((3.5+k_,-4.35,1.12));g=V((3.5,.4,.95));f_=56;fd=V((3.9,.3,1.2))
        elif sh=='max':
            c.y+=.12;g.z-=.10;c.z-=.03
            if hdk: c.y-=.12;g.z+=.10
        elif sh=='bot': g.z-=.19;c.z+=.06;g.x+=.10
        elif sh=='two': g.z-=.33;g.x+=.12;c.y+=.2
        elif d_=='o1': g.x+=.05;g.z-=.06;c.y+=.25
        else: c.x-=.55;g.x-=.75;g.z-=.28;c.y+=.55
    cam.location=c;cam.rotation_euler=(g-c).to_track_quat('-Z','Y').to_euler();cam.data.lens=f_;cam.data.dof.focus_distance=(fd-c).length;cam.data.dof.aperture_fstop=5 if S_ else 2.8 if sh in('max','bot') else 4.5
    if not S_: cam.location+=V((.006*math.sin(t*1.3),0,.006*math.sin(t*1.7+1)))
    return sh
SS=[l['shot'] for l in LN if l['shot'][0]=='s'];SC_SIDE={x:k%2 for k,x in enumerate(SS)}
# ---- render
from bpy_extras.object_utils import world_to_camera_view as WC
sc.render.engine='CYCLES';cy=sc.cycles;cy.use_adaptive_sampling=False;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.denoising_input_passes='RGB_ALBEDO_NORMAL'
cy.max_bounces=4;cy.diffuse_bounces=int(os.environ.get('DB',1));cy.glossy_bounces=2;cy.transmission_bounces=0;cy.caustics_reflective=cy.caustics_refractive=False;cy.sample_clamp_indirect=3
rd=sc.render;rd.use_persistent_data=True;rd.resolution_percentage=100;rd.film_transparent=True;sc.view_settings.view_transform='AgX'
try: sc.view_settings.look='AgX - Medium High Contrast'
except Exception as e: print(e)
sc.view_settings.exposure=.35;rd.image_settings.file_format='PNG';rd.image_settings.color_mode='RGBA';rd.image_settings.compression=15
def setq(spp,dq): cy.samples=spp;cy.denoising_quality=dq
def bots(v):
    for c in [BT]+list(BT.children_recursive): c.hide_render=not v if c.name.split('.')[0] not in() else c.hide_render
def region(sh):
    xs=[];ys=[];bpy.context.view_layer.update()
    for x in(-.75,.75):
        for y in(-.42,.36):
            for z in(-.03,1.12): p=WC(sc,cam,BT.matrix_world@V((x,y,z)));xs.append(p.x);ys.append(p.y)
    return max(0,min(xs)),min(1,max(xs)),max(0,min(ys)),min(1,max(ys))
N=int(tl['dur']*FPS);A=sys.argv[1] if len(sys.argv)>1 else 'all'
PX,PY=(1920,1080) if WIDE else (1080,1920)
CW,CH=(int(v) for v in os.environ.get('RES','720x1280').split('x'));SPP=int(os.environ.get('SPP',10))
def rend(f,p,plate=False):
    sh=pose(f);rd.use_border=False
    if sh[0]=='s':
        if plate: setq(int(os.environ.get('PSPP',48)),'HIGH');rd.resolution_x,rd.resolution_y=PX,PY;[setattr(c,'hide_render',True) for c in [BT]+list(BT.children_recursive)]
        else:
            setq(SPP,'FAST');rd.resolution_x,rd.resolution_y=int(CW*1.125),int(CH*1.125);a,b,c,d=region(sh);rd.use_border=True;rd.use_crop_to_border=True;rd.border_min_x,rd.border_max_x,rd.border_min_y,rd.border_max_y=a,b,c,d
    else: setq(SPP,'FAST');rd.resolution_x,rd.resolution_y=CW,CH
    rd.filepath=p;bpy.ops.render.render(write_still=True);return sh
if A=='plates':
    os.makedirs(S+'w/pl',exist_ok=True);G={}
    for l in LN:
        if l['shot'][0]!='s': continue
        f=int((l['t0']+.5)*FPS);p=S+f"w/pl/{l['shot']}.png";s0=time.time()
        if not os.path.exists(p) or 'PSPP' in os.environ: rend(f,p,True)
        pose(f);rd.use_border=False;rd.resolution_x,rd.resolution_y=PX,PY;reg_=region(l['shot']);cs=[WC(sc,cam,scr.matrix_world@V((x*.82,y*.82,0))) for x,y in((-1,1),(1,1),(1,-1),(-1,-1))];G[l['shot']]=dict(reg=reg_,scr=[(c.x*PX,(1-c.y)*PY) for c in cs]);print(l['shot'],round(time.time()-s0,1),flush=True)
        json.dump(G,open(S+'w/geo.json','w'))
else:
    ALL=A=='all';out=os.environ.get('OUT',S+'w/fr/');os.makedirs(out,exist_ok=True)
    if ALL: a,b=(int(v) for v in os.environ.get('RANGE',f'0,{N}').split(','));fr=list(range(a,b))
    else: fr=[int(v) for v in A.split(',')]
    for f in fr:
        p=f'{out}{f:05d}.png'
        if ALL:
            try: open(p+'.lock','x').close()
            except FileExistsError: continue
        s0=time.time();rend(f,p);print('F',f,round(time.time()-s0,2),flush=True)
