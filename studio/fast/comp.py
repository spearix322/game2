# comp.py <first> <last> <out.mp4>  or  comp.py still <f,f,..> <dir>   (plates + 3D frames + screens + cards + captions)
import sys,os,json,subprocess,math,numpy as np,cv2
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont,ImageFilter
sys.path.insert(0,os.path.dirname(__file__));sys.path[:0]=[os.environ['EP']];import screens as SCN,ep as EPS
cv2.setNumThreads(1)
S=os.environ['STUDIO_WORK']+'/w/';FR=os.environ.get('FRAMES',S+'fr/');tl=json.load(open(S+'tl.json'));L=tl['lines'];G=json.load(open(S+'geo.json'));FPS=24;WIDE=os.environ.get('ASPECT')=='16x9';W,H=(1920,1080) if WIDE else (1080,1920);N=int(tl['dur']*FPS)
F=lambda z:ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',z)
ID={l['id']:l for l in L}
def WS(n,w): return next(q[1] for q in ID[n]['words'] if q[0].lower().strip('.,!?')==w)
TIPS=[ID[k]['t0'] for k in EPS.TIPS];TE=ID['y1']['t0']
def tm(n,w): return ID[n]['t0']+w if not isinstance(w,str) else [q[1] for q in ID[n]['words'] if q[0].lower().strip('.,!?:')==w.split('#')[0].strip('.')][int((w.split('#')+[0])[1])]-.07
ZM={}
for n,w,z,x,y in EPS.ZOOM: ZM.setdefault(ID[n]['shot'],[]).append((tm(n,w),z,x,y))
def e3(u): u=min(1,max(0,u));return 1-(1-u)**3
def over(im,ov,y=0,x=0,a=1.):
    h,w=ov.shape[:2];y0,x0=max(0,y),max(0,x);y1,x1=min(H,y+h),min(W,x+w)
    if y1<=y0 or x1<=x0 or a<=0: return
    o=ov[y0-y:y1-y,x0-x:x1-x].astype(np.float32);k=o[...,3:]*(a/255);r=im[y0:y1,x0:x1];im[y0:y1,x0:x1]=(r*(1-k)+o[...,2::-1]*k).astype(np.uint8)
def pill(txt,z,bg,fg,ic=0):
    w=F(z).getlength(txt)+(110 if ic else 0);im=Image.new('RGBA',(1080,z*2+60),(0,0,0,0));x0=540-w/2-54;x1=540+w/2+54;y1=30+z*1.75
    ImageDraw.Draw(im).rounded_rectangle((x0,40,x1,y1+12),z*.6,fill=(0,0,0,150));im=im.filter(ImageFilter.GaussianBlur(9));d=ImageDraw.Draw(im);d.rounded_rectangle((x0,30,x1,y1),z*.6,fill=bg,outline=(255,255,255),width=6)
    if ic: X=x0+54;Y=(30+y1)/2;d.polygon([(X,Y-46),(X+66,Y-46),(X+66,Y+46),(X+33,Y+18),(X,Y+46)],fill=fg)
    d.text((540+(55 if ic else 0),(30+y1)/2),txt,font=F(z),fill=fg,anchor='mm');return np.array(im)
def scaled(o,z):
    h,w=o.shape[:2];return cv2.warpAffine(o,np.float32([[z,0,w/2*(1-z)],[0,z,h/2*(1-z)]]),(w,h),flags=cv2.INTER_LINEAR)
@lru_cache(None)
def bar(n,k):
    im=Image.new('RGBA',(1080,60),(0,0,0,0));d=ImageDraw.Draw(im);m_=len(TIPS);w=(798-12*m_)/m_;x=(1080-m_*w-(m_-1)*12)/2
    for j in range(m_):
        X=x+j*(w+12);d.rounded_rectangle((X-3,19,X+w+3,43),12,fill=(10,8,20,130));d.rounded_rectangle((X,22,X+w,40),9,fill=(255,255,255,100))
        p=1 if j<n else k/20 if j==n else 0
        if p>0: d.rounded_rectangle((X,22,X+max(18,w*p),40),9,fill=(255,122,58,255))
    return np.array(im)
def zoomA(sh,t,M):
    A=np.float32([[1,0,0],[0,1,0]])
    for a,z,x,y in ZM.get(sh,()):
        if t<a: break
        q=M@np.array([x,y,1.]);q=q[:2]/q[2];tx=min(0,max(W*(1-z),W/2-z*q[0]));hd_=M@np.array([500,105,1.]);ty=min(0,max(H*(1-z),H*.47-z*q[1],372-z*hd_[1]/hd_[2]));e=e3((t-a)/.24);z2=z*(1+.03*min(1,(t-a)/2)) ;B=np.float32([[z,0,tx],[0,z,ty]]);A=A*(1-e)+B*e
    return A
yy,xx=np.mgrid[0:H,0:W];VG=(1-.20*np.clip(((xx/W-.5)**2*(1.3 if WIDE else 1.1)+(yy/H-.48)**2*(1.0 if WIDE else 1.3))*1.9,0,1)).astype(np.float32)[...,None]
def bloom(im):
    s=cv2.resize(im,(W//8,H//8),interpolation=cv2.INTER_AREA).astype(np.float32);b=np.clip(s.max(2,keepdims=True)-205,0,50)/50*s;b=cv2.GaussianBlur(b,(0,0),5);b=cv2.resize(b,(W,H));return np.clip(im+.34*b,0,255)
PL={}
def plate(sh):
    if sh not in PL:
        p=cv2.imread(S+f'pl/{sh}.png',-1);PL.clear();PL[sh]=p.astype(np.float32)
    return PL[sh]
def frame(f):
    t=f/FPS;i=max([k for k,l in enumerate(L) if l['t0']-(.06 if l['sp']!='none' else 0)<=t] or [0]);l=L[i];sh=l['shot'];fr=cv2.imread(FR+f'{f:05d}.png',-1);assert fr is not None,f
    end=L[i+1]['t0'] if i+1<len(L) else tl['dur'];u=t-l['t0'];q=u/(end-l['t0'])
    if sh[:2]!='s_':
        im=cv2.resize(fr[...,:3],(W,H),interpolation=cv2.INTER_LANCZOS4);b=cv2.GaussianBlur(im,(0,0),1.6);im=cv2.addWeighted(im,1.35,b,-.35,0).astype(np.float32)
    else:
        P=plate(sh);g=G[sh];src=np.array(SCN.draw(sh,t))[...,::-1].astype(np.uint8);M=cv2.getPerspectiveTransform(np.float32([(0,0),(1000,0),(1000,1000),(0,1000)]),np.float32(g['scr']))
        A=zoomA(sh,t,M);A3=np.vstack([A,[0,0,1]]);wa=lambda q:cv2.warpAffine(q,A,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        sc=cv2.warpPerspective(src,A3@M,(W,H),flags=cv2.INTER_LINEAR if A[0,0]>1.1 else cv2.INTER_AREA).astype(np.float32);PM=np.dstack([P[...,:3]*(P[...,3:]/255),P[...,3]/255])
        a0,a1,b0,b1=g['reg'];rw,rh=round(fr.shape[1]*W/RX),round(fr.shape[0]*H/RY);x0=round(math.floor(a0*RX)*W/RX);y1=H-round(math.floor(b0*RY)*H/RY);y0=y1-rh
        r=cv2.resize(fr,(rw,rh),interpolation=cv2.INTER_CUBIC).astype(np.float32);x1=min(W,x0+rw);yt=max(0,y0);yb=min(H,y1);r=r[yt-y0:yb-y0,:x1-x0];h_,w_=r.shape[:2]
        k=np.ones((h_,w_),np.float32);n=26;rp=np.linspace(0,1,n)
        if x0>2: k[:,:n]*=rp
        if x1<W-2: k[:,-n:]*=rp[::-1]
        if yt>2: k[:n]*=rp[:,None]
        if yb<H-2: k[-n:]*=rp[::-1][:,None]
        k=k[...,None];rp_=np.dstack([r[...,:3]*(r[...,3:]/255),r[...,3]/255]);PM[yt:yb,x0:x1]=PM[yt:yb,x0:x1]*(1-k)+rp_*k
        PM=wa(PM);im=PM[...,:3]+sc*(1-PM[...,3:])
    CX,CY=.5,.45;pz=1+.10*(1-e3(u/.22)) if i else 1.0   # punch on every cut
    if pz>1.001: im=cv2.warpAffine(im,np.float32([[pz,0,W/2*(1-pz)],[0,pz,H*.45*(1-pz)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    if BT_: pz=1+.022*math.exp(-((t/BT_)%1)*5)
    for a,z,x,y in getattr(EPS,'CUTS',()):
        if max(a,l['t0']-.06)<=t and a>=l['t0']-.06: pz*=z;CX,CY=x,y
    if BT_ and pz>1.001: im=cv2.warpAffine(im,np.float32([[pz,0,W*CX*(1-pz)],[0,pz,H*CY*(1-pz)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    im=np.clip(im,0,255);im=bloom(im)*VG
    for a in TIPS:
        if a<=t<a+.13: im=im*(1-.3*(1-(t-a)/.13))+255*.3*(1-(t-a)/.13)
    im=np.clip(im,0,255).astype(np.uint8)
    if t<ID['q2']['t0']-.12: z=1+.9*(1-e3((t+.12)/.25))+.03*math.sin(t*14);over(im,scaled(PLIM,z),1290,int(10*math.sin(t*60)*max(0,1-t/.5)))
    for n,a,w,o in BADGES:
        a+=ID[n]['t0'];e=next((l['t0'] for l in L if l['t0']>ID[n]['t0']+.1),tl['dur'])-.1
        if a<=t<e:
            if w: k=min(len(o)-1,int((t-a)/1.0*len(o)));o=o[k];z=1
            else: o=o[0];z=1+.26*(1-e3((t-a)/.2))
            over(im,scaled(o,z*(1+.04*math.exp(-((t/BT_)%1)*6)) if BT_ else z),1400)
    if TIPS and TIPS[0]<=t<TE:
        n=sum(c<=t for c in TIPS)-1;e=(TIPS+[TE])[n+1];over(im,bar(n,int(20*(t-TIPS[n])/(e-TIPS[n]))),150)
    sv=tm('y3','save')
    if t>=sv: z=1+.7*(1-e3((t-sv)/.22))+.035*math.sin((t-sv)*9);over(im,scaled(PSV,z),1400,0,min(1,(t-sv)/.08+.3))
    c=cv2.imread(S+f'cap/{f:05d}.png',-1)
    if c is not None: over(im,c[...,[2,1,0,3]],700 if WIDE else 0,420 if WIDE else 0)
    d=tl['dur']-t
    return im
PLIM=pill(EPS.HOOK,min(92,int(92*13/max(1,len(EPS.HOOK)))),(214,34,58,255),(255,255,255));PSV=pill('SAVE THIS',112,(255,122,58,255),(24,10,4),1)
BT_=getattr(EPS,'BEAT',0);COL=dict(red=((214,34,58,255),(255,255,255)),orange=((255,122,58,255),(24,10,4)),green=((32,178,98,255),(255,255,255)),dark=((20,18,32,255),(255,140,80)))
BADGES=[(n,a,k=='t',[pill(x[:j]+('|' if k=='t' else ''),96,*COL[c]) for j in (range(len(x)+1) if k=='t' else [len(x)])]) for n,a,k,x,c in getattr(EPS,'BADGE',())]
RES=os.environ.get('RES','720x1280').split('x');RX,RY=int(int(RES[0])*1.125),int(int(RES[1])*1.125)
if __name__=='__main__':
    if sys.argv[1]=='still':
        for f in sys.argv[2].split(','): cv2.imwrite(f'{sys.argv[3]}/{int(f):05d}.jpg',frame(int(f)))
    else:
        a,b=int(sys.argv[1]),min(N,int(sys.argv[2]));p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 24 -i - -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -preset veryfast -crf 12 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 {sys.argv[3]}'.split(),stdin=subprocess.PIPE)
        for f in range(a,b): p.stdin.write(frame(f).tobytes())
        p.stdin.close();sys.exit(p.wait())
