import bpy,math,sys,random
from mathutils import Vector as V
SC=sys.argv[1];OUT=sys.argv[2];A=SC=='A'
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;C=sc.collection
def lin(h): h=h.lstrip('#');return [((int(h[i:i+2],16)/255+.055)/1.055)**2.4 for i in(0,2,4)]+[1]
MM={}
def mt(c,em=0,r=.75):
    k=(c,em,r)
    if k in MM: return MM[k]
    m=bpy.data.materials.new('m');m.use_nodes=True;nt=m.node_tree;b=next(x for x in nt.nodes if x.type=='BSDF_PRINCIPLED');I=b.inputs;I['Base Color'].default_value=lin(c);I['Roughness'].default_value=r
    if em: I['Emission Color'].default_value=lin(c);I['Emission Strength'].default_value=em
    else:
        I['Subsurface Weight'].default_value=.12;I['Subsurface Scale'].default_value=.05;t=nt.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=9;t.inputs['Detail'].default_value=4;g=nt.nodes.new('ShaderNodeTexCoord');p=nt.nodes.new('ShaderNodeBump');p.inputs['Strength'].default_value=.35;p.inputs['Distance'].default_value=.03;nt.links.new(g.outputs['Object'],t.inputs[0]);nt.links.new(t.outputs[0],p.inputs['Height']);nt.links.new(p.outputs[0],b.inputs['Normal'])
    MM[k]=m;return m
def reg(o,m,p,loc,rot,s=None):
    o.data.materials.append(m);o.parent=p;o.location=loc;o.rotation_euler=rot
    if s: o.scale=s
    for f in getattr(o.data,'polygons',[]): f.use_smooth=True
    return o
def box(c,p,loc,s,b=.04,rot=(0,0,0),**k):
    bpy.ops.mesh.primitive_cube_add(size=1);o=bpy.context.object;o.data.transform(__import__('mathutils').Matrix.Diagonal((*s,1)));d=o.modifiers.new('b','BEVEL');d.width=b;d.segments=5;return reg(o,mt(c,**k),p,loc,rot)
def sph(c,p,loc,s,rot=(0,0,0),**k): bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=18,radius=1);return reg(bpy.context.object,mt(c,**k),p,loc,rot,s if isinstance(s,tuple) else (s,)*3)
def cyl(c,p,loc,r,h,rot=(0,0,0),r2=None,**k):
    bpy.ops.mesh.primitive_cone_add(vertices=40,radius1=r,radius2=r if r2 is None else r2,depth=h);o=bpy.context.object;d=o.modifiers.new('b','BEVEL');d.width=min(r,h)*.2;d.segments=3;d.limit_method='ANGLE';return reg(o,mt(c,**k),p,loc,rot)
def tor(c,p,loc,R,r,rot=(0,0,0)): bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r);return reg(bpy.context.object,mt(c,r=.35),p,loc,rot)
def rod(c,p,a,b,r): a,b=V(a),V(b);o=cyl(c,p,(a+b)/2,r,(b-a).length+r);o.rotation_euler=(b-a).to_track_quat('Z','Y').to_euler();return o
def emp(loc,rz=0,s=1,p=None): o=bpy.data.objects.new('e',None);C.objects.link(o);o.location=loc;o.rotation_euler=(0,0,rz);o.scale=(s,)*3;o.parent=p;return o
FT=bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf')
def txt(s,c,p,loc,z,rot,ex=.02,**k): d=bpy.data.curves.new('t','FONT');d.body=s;d.font=FT;d.size=z;d.extrude=ex;d.bevel_depth=.006;d.align_x='CENTER';d.align_y='CENTER';o=bpy.data.objects.new('t',d);C.objects.link(o);return reg(o,mt(c,**k),p,loc,rot)
w1,w2,fl,bg=('#5b6bc0','#4a58a8','#c98a5e','#2b2a5c') if A else ('#ffd9a8','#ffc88c','#d99a6a','#ff9f80')
# room: floor + two walls; camera looks from +x,-y... front corner at (+,-)
box(fl,None,(0,0,-.15),(4,4,.3),.08);box(w1,None,(-2.06,.0,1.45),(.22,4,3.5),.08);box(w2,None,(0,2.06,1.45),(4.3,.22,3.5),.08)
for k in range(7): box('#00000'+'0' if 0 else ('#b87a50' if A else '#c98a5c'),None,(0,-1.72+.57*k,.003),(3.9,.02,.012),.004)
cyl('#e8596a' if A else '#4fb6a5',None,(.45,-.55,.02),1.25,.05);cyl('#f6e7cf',None,(.45,-.55,.035),.95,.05)
# window on back wall
box('#fff3e0',None,(.95,1.93,1.95),(1.2,.08,1.15),.03);box('#1c2260' if A else '#8fdcff',None,(.95,1.9,1.95),(1.02,.06,.97),.01,em=.25 if A else .8)
box('#fff3e0',None,(.95,1.86,1.95),(.05,.05,1),.01);box('#fff3e0',None,(.95,1.86,1.95),(1.05,.05,.05),.01);sph('#fff0b8' if A else '#ffd84a',None,(1.2,1.85,2.2),(.13,.04,.13),em=3)
# shelf + books on left wall
box('#a8683a',None,(-1.78,.75,2.25),(.36,1.3,.07),.02)
for k in range(7): box(['#ef6a5a','#ffc145','#4fb6a5','#5b8def','#f6e7cf','#b06cd8','#ff8f5e'][k],None,(-1.8,.25+.14*k,2.28+.22+.03*(k%3)),(.26,.11,.4+.06*(k%3)),.02)
cyl('#f6e7cf',None,(-1.78,1.3,2.38),.09,.16)
for k in range(6): a=k*1.05;sph('#4caf6a',None,(-1.78+.08*math.cos(a),1.3+.08*math.sin(a),2.55),(.05,.08,.15),(.5*math.sin(a),.5*math.cos(a),a))
# desk against left wall
D=emp((-1.2,-.35,0));box('#a8683a',D,(0,0,.78),(1.0,2.1,.1),.03)
for x in(-.4,.4):
    for y in(-.92,.92): box('#8a5230',D,(x,y,.37),(.1,.1,.75),.02)
box('#2a2740',D,(-.28,.1,1.33),(.1,1.15,.78),.04);box('#ff3b55' if A else '#3ddc84',D,(-.222,.1,1.33),(.02,1.03,.66),.01,em=.7);cyl('#2a2740',D,(-.28,.1,.92),.05,.2);cyl('#2a2740',D,(-.25,.1,.845),.2,.03)
R=(math.pi/2,0,math.pi/2)
if A: txt('ERROR','#ffffff',D,(-.2,.1,1.4),.27,R,em=1.2);txt('99+','#ffffff',D,(-.2,.1,1.13),.2,R,em=1.2)
else: rod('#ffffff',D,(-.19,-.14,1.33),(-.19,.03,1.16),.035);rod('#ffffff',D,(-.19,.03,1.16),(-.19,.36,1.53),.035)
box('#f6e7cf',D,(.2,.1,.85),(.28,.85,.05),.02);[box('#5b8def' if (k*j)%5 else '#ff8f5e',D,(.1+.085*j,-.25+.1*k,.885),(.065,.08,.03),.01) for k in range(8) for j in range(3)]
cyl('#ffc145',D,(.15,.85,.94),.1,.2);tor('#ffc145',D,(.15,.72,.94),.055,.018,(0,math.pi/2,0));cyl('#ef6a5a',D,(.1,-.85,.86),.13,.04);rod('#ef6a5a',D,(.1,-.85,.86),(-.05,-.85,1.3),.025);cyl('#ef6a5a',D,(.05,-.85,1.38),.17,.2,(0,.5,0),.06);sph('#ffe7a8',D,(.1,-.85,1.3),.07,em=9)
# tiny people
def maxi(loc,rz,s,mode):
    e=emp(loc,rz,s);H='#e2483f';S='#f5b58c'
    for g in(-1,1): cyl('#3a4a8c',e,(g*.13,0,.2),.11,.4);sph('#ffffff',e,(g*.13,-.06,.05),(.13,.19,.09))
    sph(H,e,(0,0,.68),(.34,.28,.4));tor('#b9332f',e,(0,0,.98),.17,.07);h=emp((0,0,1.0),0,1,e)
    sph(S,h,(0,0,.38),(.42,.4,.4));[sph('#6b2f1c',h,(x,y,z),r) for x,y,z,r in((-.28,0,.66,.2),(0,-.1,.77,.22),(.27,0,.68,.2),(0,.2,.62,.32),(-.36,.1,.48,.16),(.36,.1,.48,.16),(-.14,-.24,.72,.14),(.15,-.24,.72,.14))]
    for g in(-1,1):
        sph(S,h,(g*.42,0,.34),.08);sph('#ffffff',h,(g*.155,-.34,.4),(.125,.07,.13));sph('#201830',h,(g*.15,-.405,.4 if mode!='sad' else .42),(.045,.025,.05) if mode=='sad' else (.06,.03,.07));tor('#201830',h,(g*.155,-.395,.4),.135,.018,(math.pi/2,0,0));sph('#ef7f74',h,(g*.28,-.31,.22),(.06,.03,.045))
    sph('#e88f6c',h,(0,-.42,.3),.055)
    if mode=='sad': sph('#5a1522',h,(0,-.37,.15),(.07,.04,.085))
    else: sph('#5a1522',h,(0,-.365,.17),(.13,.05,.075));sph('#ffffff',h,(0,-.385,.205),(.11,.04,.03))
    for g in(-1,1):
        a=(g*.3,0,.85);b=(g*.58,-.05,1.02) if mode=='sad' else (g*.55,-.05,1.05);c_=(g*.42,-.18,1.42) if mode=='sad' else (g*.62,-.1,1.5);rod(H,e,a,b,.095);sph(H,e,b,.1);rod(H,e,b,c_,.085);sph(S,e,c_,.11)
    return e
def boti(loc,rz,s,L=.3,Rr=.3):
    e=emp(loc,rz,s);O='#f07a35'
    for x in(-.27,-.09,.09,.27): box('#c4541c',e,(x,0,.08),(.12,.3,.18),.04)
    box(O,e,(0,0,.48),(.82,.62,.66),.15);cyl('#2a2740',e,(0,0,.88),.02,.2);sph('#ffd45e',e,(0,0,1.02),.075,em=4)
    for g in(-1,1): box('#201830',e,(g*.18,-.31,.55),(.11,.05,.19),.03);sph('#ffffff',e,(g*.18+.02,-.34,.6),.022);sph('#ff9db4',e,(g*.3,-.31,.4),(.06,.02,.04));box('#c4541c',e,(g*.5,0,.45+.16*(1 if (L if g<0 else Rr)>1 else 0)),(.28,.16,.16),.06,(0,-g*(L if g<0 else Rr),0))
    sph('#5a1522',e,(0,-.315,.37),(.09,.03,.06));return e
def bugi(loc,rz,s,ko=0):
    e=emp(loc,rz,s);i=emp((0,0,0),0,1,e)
    if ko: i.rotation_euler=(math.pi,0,0);i.location=(0,0,.62)
    sph('#d8344a',i,(0,.1,.42),(.52,.62,.42));box('#3b1530',i,(0,.1,.44),(.03,1.2,.82),.01);sph('#3b1530',i,(0,-.48,.42),(.34,.27,.3))
    for x,y,z,r in((-.28,.0,.72,.1),(.28,.0,.72,.1),(-.3,.34,.64,.09),(.3,.34,.64,.09),(-.14,-.22,.76,.07),(.14,-.22,.76,.07)): sph('#3b1530',i,(x,y,z),(r,r,.07))
    for g in(-1,1):
        sph('#ffffff',i,(g*.13,-.69,.5),.105);sph('#201830',i,(g*.11,-.78,.49),.045);rod('#ffb33f',i,(g*.26,-.74,.68),(g*.04,-.8,.58),.028);rod('#3b1530',i,(g*.1,-.55,.68),(g*.24,-.72,.98),.022);sph('#d8344a',i,(g*.24,-.72,1.0),.055)
        for k in range(3): y=-.22+.3*k;rod('#3b1530',i,(g*.42,y,.3),(g*.72,y-.05,.45),.035);rod('#3b1530',i,(g*.72,y-.05,.45),(g*.86,y-.08,.03 if not ko else .1),.035)
    for k in range(4): cyl('#ffffff',i,(-.1+.068*k,-.72,.32),.028,.08,(math.pi,0,0),.003)
if A:
    maxi((-.02,-.62,.05),.55,1.14,'sad');bugi((.95,.85,.02),.45,1.2);bt=boti((1.0,-1.35,0),.75,.8)
    for k,(x,y) in enumerate(((1.6,-.3),(-.2,1.45),(-.3,-1.75))): bugi((x,y,0),.3+k*1.3,.3)
    for k in range(7): box('#f6e7cf',None,(-.5+.37*k%1.9,-1.5+.23*((k*5)%4),.06),(.24,.3,.015),.004,(0,0,k*.9))
else:
    maxi((-.1,-.4,.22),.5,1.15,'hap');boti((1.05,-1.0,.16),.45,1.05,1.2,1.2);bugi((1.25,1.1,0),2.3,.62,1)
    random.seed(3)
    for k in range(90): box(random.choice(['#ef6a5a','#ffc145','#4fb6a5','#5b8def','#ffffff','#b06cd8']),None,(random.uniform(-1.8,1.9),random.uniform(-1.9,1.8),random.choice([.05,random.uniform(.3,3.1)])),(.09,.06,.012),.003,(random.uniform(-.6,.6),random.uniform(-.6,.6),k))
    for k,c in enumerate(('#ef6a5a','#ffc145','#4fb6a5')): p=V((1.45+.25*(k%2),.1+.3*k,2.3+.28*(k%2)));sph(c,None,p,(.22,.22,.27),r=.25);rod('#ffffff',None,p-V((0,0,.27)),(1.55,.5,.7),.007)
    for k in range(9): z=3.02-.22*(1-((k%4)-2)**2/4);rod(['#ef6a5a','#ffc145','#4fb6a5'][k%3],None,(-1.8+.42*k,1.9,z),(-1.8+.42*k,1.9,z-.16),.06)
def area(loc,c,e,z,t=(0,0,.8)): d=bpy.data.lights.new('a','AREA');d.size=z;d.energy=e;d.color=lin(c)[:3];o=bpy.data.objects.new('a',d);C.objects.link(o);o.location=loc;o.rotation_euler=(V(t)-V(loc)).to_track_quat('-Z','Y').to_euler()
if A: area((3.5,-4.5,6),'#b8c4ff',420,2);area((-.2,-.5,2.6),'#ff5060',45,.6,(-.3,-.6,0));area((5,2,3),'#ff7a5a',190,2)
else: area((3.5,-4.5,6.5),'#fff0d8',430,1.5);area((5,2,3),'#ffc0a0',120,3)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;b=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND');b.inputs[0].default_value=lin('#8088d8' if A else '#ffe8d8');b.inputs[1].default_value=.45 if A else .55
box(bg,None,(0,0,-.9),(60,60,.2),0);P=box('#ffffff' if 0 else ('#3d3c7a' if A else '#ffb79a'),None,(0,0,-.55),(4.4,4.4,.5),.15)
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c'));C.objects.link(cam);sc.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=11.3;cam.data.sensor_fit='VERTICAL';d=V((1,-1,.82)).normalized();cam.location=V((0,0,1.2))+d*14;cam.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler()
sc.render.engine='CYCLES';cy=sc.cycles;cy.samples=48;cy.use_denoising=True;cy.max_bounces=4;rd=sc.render;rd.resolution_x,rd.resolution_y=1080,1920;rd.filepath=OUT;sc.view_settings.view_transform='AgX'
try: sc.view_settings.look='AgX - Medium High Contrast'
except Exception: pass
sc.view_settings.exposure=.5 if A else .25;bpy.ops.render.render(write_still=True)
