# pixel-game kit: 216x384 canvas, x5 nearest. Sprites are drawn small, outlined, then scaled by whole numbers.
import json,os,math,random
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont
S=os.environ['STUDIO_WORK']+'/w/';HERE=os.path.dirname(os.path.abspath(__file__));W,H=216,384
tl=json.load(open(S+'tl.json'));L=tl['lines'];ID={l['id']:l for l in L};D=tl['dur']
K='#1a1423';CR='#f6ead2';OR='#f07a35';YE='#ffd84a';RED='#e43b44';GR='#63c74d';BL='#4a9ce6';WHT='#ffffff'
@lru_cache(None)
def F(z): return ImageFont.truetype(HERE+'/PressStart2P.ttf',z,layout_engine=ImageFont.Layout.BASIC)
def wt(n,w,k=0): return [q[1] for q in ID[n]['words'] if q[0].lower().strip('.,!?:')==w][k]
def e3(u): u=min(1,max(0,u));return 1-(1-u)**3
def back(u): u=min(1,max(0,u));return 1+2.7*(u-1)**3+1.7*(u-1)**2
def dr(im): d=ImageDraw.Draw(im);d.fontmode='1';return d
def tw(s,z=8): return int(F(z).getlength(s))
def text(im,x,y,s,c=WHT,z=8,out=None,sh=None,al='l'):
    d=dr(im);x=int(x-(tw(s,z)/2 if al=='c' else tw(s,z) if al=='r' else 0));y=int(y)
    if out:
        o=max(1,z//8)
        for a in range(-o,o+1):
            for b in range(-o,o+2): d.text((x+a,y+b),s,font=F(z),fill=out)
    if sh: d.text((x+max(1,z//8),y+max(1,z//8)),s,font=F(z),fill=sh)
    d.text((x,y),s,font=F(z),fill=c)
def outline(im,c=(26,20,35,255)):
    a=im.getchannel('A').point(lambda v:255 if v else 0);o=Image.new('RGBA',im.size,(0,0,0,0));s=Image.new('RGBA',im.size,c)
    for p in((1,0),(-1,0),(0,1),(0,-1)): m=Image.new('L',im.size,0);m.paste(a,p);o.paste(s,(0,0),m)
    o.alpha_composite(im);return o
def R(d,x,y,w,h,c):
    if w>0 and h>0: d.rectangle((x,y,x+w-1,y+h-1),fill=c)
@lru_cache(None)
def claude(mouth=0,eye='o',arm=0,leg=0,hat=0):   # 30x30, feet at 28
    im=Image.new('RGBA',(30,30),(0,0,0,0));d=dr(im);O,Q,hi='#f07a35','#c4541c','#ff9c5a'
    for k,x in enumerate((7,11,16,20)): R(d,x,22,3,5-(1 if (k+leg)%2 and leg else 0),Q)
    ya={0:14,1:8,2:14}[arm];yb={0:14,1:8,2:8}[arm];R(d,1,ya,5,4,Q);R(d,24,yb,5,4,Q)
    d.rounded_rectangle((4,7,25,22),3,fill=O);R(d,6,8,18,1,hi);R(d,5,20,20,2,Q);R(d,14,3,2,4,K);R(d,13,1,4,3,YE)
    for x in(9,18):
        if eye=='o': R(d,x,10,3,6,K);R(d,x+1,11,1,2,WHT)
        elif eye=='-': R(d,x,13,3,1,K)
        elif eye=='^': R(d,x-1,13,1,2,K);R(d,x,12,3,1,K);R(d,x+3,13,1,2,K)
        elif eye=='>': R(d,x,11,3,4,K);R(d,x+1,12,1,1,WHT);R(d,x-1+(0 if x>12 else 0),9,5,1,K)
    R(d,6,16,2,1,'#ff8fb0');R(d,22,16,2,1,'#ff8fb0')
    if mouth==0: R(d,13,18,4,1,K)
    elif mouth==1: R(d,13,17,4,2,'#6a1020')
    else: R(d,12,17,6,3,'#6a1020');R(d,13,19,4,1,'#ff8fb0')
    if hat: R(d,6,4,18,3,RED);R(d,8,2,13,3,RED);R(d,21,6,7,1,'#a3242f')
    return outline(im)
@lru_cache(None)
def person(mouth=0,eye='o',arm='down',who='max',zz=0):   # 40x52, waist-up figure
    im=Image.new('RGBA',(40,52),(0,0,0,0));d=dr(im)
    P=dict(max=('#6b2f1a','#94472a','#d93a3f','#a3242f'),mom=('#b9b4c8','#dcd8e8','#b06cd8','#7d44a8'),pal=('#22304a','#3a5578','#3e9a5a','#2a6b40'))[who];h,hh,c,cd=P;s,sd='#f2b48a','#d98d66'
    d.rounded_rectangle((9,32,30,51),5,fill=c);R(d,13,32,14,3,cd);R(d,17,35,1,6,CR);R(d,22,35,1,6,CR);R(d,12,45,16,1,cd)
    if arm=='down': R(d,6,36,4,13,c);R(d,30,36,4,13,c);R(d,6,48,4,3,s);R(d,30,48,4,3,s)
    elif arm=='up':
        for q in range(8): R(d,7-q//2,37-q*2,4,4,c);R(d,29+q//2,37-q*2,4,4,c)
        R(d,2,17,5,6,s);R(d,33,17,5,6,s)
    elif arm=='head': R(d,4,30,4,10,c);R(d,32,30,4,10,c);R(d,4,22,4,9,s);R(d,32,22,4,9,s)
    elif arm=='hold': R(d,6,36,4,8,c);R(d,30,36,4,8,c);R(d,9,42,6,4,s);R(d,25,42,6,4,s)
    R(d,17,29,6,4,sd);d.rounded_rectangle((9,10,30,30),6,fill=s);R(d,7,18,3,5,s);R(d,30,18,3,5,s)
    for x,y,r in((10,9,4),(15,6,5),(21,5,5),(27,7,5),(30,12,3),(9,13,3)): d.ellipse((x-r,y-r,x+r,y+r),fill=h)
    for x,y in((13,5),(20,3),(26,5)): R(d,x,y,3,1,hh)
    R(d,11,11,18,3,h);[R(d,x,14,3,1,h) for x in(12,18,25)]
    if who=='mom': d.ellipse((15,-3,25,5),fill=h);R(d,18,-1,4,1,hh)
    for x in(11,22):
        g=K if who!='pal' else sd;R(d,x,16,8,8,g);R(d,x+1,17,6,6,WHT if eye not in'-^' else s)
        if eye=='o': R(d,x+3,19,3,3,K);R(d,x+4,19,1,1,WHT)
        elif eye=='O': R(d,x+3,19,2,2,K)
        elif eye=='-': R(d,x+2,20,4,1,K)
        elif eye=='^': R(d,x+2,19,4,1,K);R(d,x+1,20,1,2,K);R(d,x+6,20,1,2,K)
        elif eye=='u': R(d,x+3,17,3,3,K)
    R(d,19,18,3,1,K if who!='pal' else s);R(d,19,23,3,2,sd);R(d,10,25,3,1,'#ee8a78');R(d,27,25,3,1,'#ee8a78')
    if mouth==0: R(d,18,27,5,1,'#6a1020')
    elif mouth==1: R(d,18,26,5,2,'#6a1020')
    elif mouth==2: R(d,17,26,7,3,'#6a1020');R(d,18,26,5,1,WHT)
    elif mouth==3: R(d,18,27,5,1,'#6a1020');R(d,17,28,1,1,'#6a1020');R(d,23,28,1,1,'#6a1020')
    elif mouth==4: R(d,15,26,11,3,'#c9c9d6');[R(d,x,27,1,1,K) for x in(17,20,23)]
    return outline(im)
@lru_cache(None)
def bug(f=0,flat=0,ko=0):   # 24x18
    im=Image.new('RGBA',(24,18),(0,0,0,0));d=dr(im)
    if flat: d.ellipse((2,11,21,16),fill='#63c74d');R(d,5,13,3,1,K);R(d,10,13,3,1,K);return outline(im)
    for k,x in enumerate((7,12,17)): R(d,x-(1 if (f+k)%2 else 0),13,2,4,K)
    d.ellipse((5,3,22,14),fill='#63c74d');R(d,13,4,1,10,'#3e8948');[R(d,x,y,2,2,'#265c42') for x,y in((15,6),(18,9),(14,11))];d.ellipse((1,5,10,14),fill='#3e8948')
    R(d,3,1,1,5,K);R(d,7,1,1,5,K);R(d,2,8,3,3,WHT);R(d,6,8,3,3,WHT);R(d,2,9,2,2,RED);R(d,6,9,2,2,RED);R(d,3,12,5,1,WHT);return outline(im)
@lru_cache(64)
def up(fn,z,*a,**k): pass
_C={}
def put(im,s,x,y,z=1,flip=0,sx=1,sy=1,a=None):   # x = centre, y = feet
    k=(id(s),z,flip,round(sx,2),round(sy,2))
    if k not in _C: q=s.transpose(0) if flip else s;_C[k]=(s,q.resize((max(1,round(s.width*z*sx)),max(1,round(s.height*z*sy))),0))
    q=_C[k][1];im.alpha_composite(q,(0,0)) if 0 else paste(im,q,int(x-q.width/2),int(y-q.height))
def paste(im,q,x,y): im.paste(q,(x,y),q)
def mouth(l,t):
    p=next((p[0] for p in l['ph'] if p[1]<=t<p[2]),'');c=p.strip('ˈˌ')[:1]
    return 0 if not c else 2 if c in 'aɑæɛʌɔoOAIWYʊəɐɚiɪue' and c in 'aɑæʌɔoɛ' else 1 if c.isalpha() and c not in 'mbpfv' else 0
def dith(im,cs,y0,y1):
    d=dr(im);n=len(cs);h=(y1-y0)/n
    for k,c in enumerate(cs):
        a=int(y0+k*h);R(d,0,a,W,int(h)+2,c)
        if k:
            for x in range(0,W,2): d.point([(x,a),(x+1,a+1)],fill=cs[k-1]);d.point((x if (x//2)%2 else x+1,a+3),fill=cs[k-1]);d.point((x if (x//2)%2 else x+1,a-2),fill=c)
def win(im,x,y,w,h,title=None,bg=CR,bar='#3a5fb0'):
    d=dr(im);x,y,w,h=int(x),int(y),int(w),int(h)
    if w<8 or h<8: return
    R(d,x+3,y+3,w,h,'#120d1c');R(d,x,y+1,w,h-2,K);R(d,x+1,y,w-2,h,K);R(d,x+2,y+2,w-4,h-4,bg)
    if title is not None: R(d,x+2,y+2,w-4,11,bar);text(im,x+5,y+4,title,WHT)
def meter(im,x,y,w,p,c,h=8):
    d=dr(im);R(d,x-1,y-1,w+2,h+2,K);R(d,x,y,w,h,'#584050');q=int(w*min(1,max(0,p)));R(d,x,y,q,h,c);R(d,x,y+1,q,2,'#ffffff') if q else None
    for k in range(1,10): R(d,x+w*k//10,y,1,h,K)
def burst(im,x,y,u,n=14,cs=('#ffd84a','#ffffff','#63c74d','#f07a35'),r=34,sz=3,g=60,seed=0):
    if not 0<=u<.7: return
    rn=random.Random(seed);d=dr(im)
    for k in range(n):
        a=rn.uniform(0,6.28);v=rn.uniform(.5,1)*r*3.2;X=x+math.cos(a)*v*u*(1-u*.6);Y=y+math.sin(a)*v*u*(1-u*.6)-20*u+g*u*u*2;z=max(1,round(sz*(1-u/.75)));R(d,int(X),int(Y),z,z,cs[k%len(cs)])
def rays(im,cx,cy,t,c1,c2,n=16):
    R(dr(im),0,0,W,H,c1);d=dr(im)
    for k in range(n): a=6.2832*k/n+t*.35;d.polygon([(cx,cy),(cx+500*math.cos(a),cy+500*math.sin(a)),(cx+500*math.cos(a+3.1416/n),cy+500*math.sin(a+3.1416/n))],fill=c2)
# karaoke captions: up to two lines of 16 px type, the spoken word in a box
def chunks():
    o=[]
    for l in L:
        c=[]
        for w in l['words']:
            if c and (len(wrap([q[0] for q in c]+[w[0]]))>2 or len(c)>=4 or c[-1][0][-1] in '.!?,' ): o.append((l,c));c=[]
            c.append(w)
        o.append((l,c))
    r=[]
    for l,c in o:   # no one-word flashes
        if r and r[-1][0] is l and (len(c)==1 or len(r[-1][1])==1) and len(r[-1][1])+len(c)<=5 and len(wrap([q[0] for q in r[-1][1]+c]))<=2: r[-1]=(l,r[-1][1]+c)
        else: r.append((l,c))
    return r
def wrap(ws,m=196,g=10):
    o=[[]];
    for w in ws:
        if o[-1] and sum(tw(q,16)+g for q in o[-1])+tw(w,16)>m: o.append([])
        o[-1].append(w)
    return o
CH=chunks()
def caption(im,t,y=262):
    q=None
    for k,(l,c) in enumerate(CH):
        a=c[0][1]-.05;b=CH[k+1][1][0][1]-.05 if k+1<len(CH) else c[-1][2]+.5;b=min(b,c[-1][2]+.5)
        if a<=t<b: q=(l,c,a)
    if not q: return
    l,c,a=q;ac=max([j for j,w in enumerate(c) if w[1]-.04<=t] or [0]);ls=wrap([w[0] for w in c]);j=0;dy=int(5*(1-e3((t-a)/.12)));y0=y-(len(ls)*22)//2+dy;d=dr(im)
    wd=[sum(tw(w,16)+10 for w in r)-10 for r in ls];X=min(108-w//2 for w in wd)-8;h=len(ls)*22+6;d.rectangle((X+1,y0-6,215-X-1,y0-6+h+3),fill='#120d1c');d.rectangle((X-1,y0-4,216-X,y0-8+h+3),fill='#120d1c')
    for r,w_ in zip(ls,wd):
        x=108-w_//2
        for w in r:
            n=tw(w,16)
            if j==ac: R(d,x-3,y0-3,n+5,21,OR);R(d,x-4,y0-1,n+7,17,OR)
            text(im,x,y0,w,WHT if j<=ac else '#8d86a8',16,sh=K if j==ac else None);x+=n+10;j+=1
        y0+=22
