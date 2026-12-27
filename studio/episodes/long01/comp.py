# comp.py <first> <last> <out.mp4>  or  comp.py still <f,f,..> <dir>   (plates + 3D frames + screens + cards + captions)
import sys,os,json,subprocess,math,numpy as np,cv2
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont,ImageFilter
sys.path.insert(0,os.path.dirname(__file__));import screens as SCN
cv2.setNumThreads(1)
S=os.environ['STUDIO_WORK']+'/w/';FR=os.environ.get('FRAMES',S+'fr/');tl=json.load(open(S+'tl.json'));L=tl['lines'];G=json.load(open(S+'geo.json'));FPS=24;WIDE=os.environ.get('ASPECT')=='16x9';W,H=(1920,1080) if WIDE else (1080,1920);N=int(tl['dur']*FPS)
F=lambda z:ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',z)
CARD=dict(ch1=('MISTAKE 1','No plan','9:00 AM'),ch2=('MISTAKE 2','Nothing written down','10:30 AM'),ch3=('MISTAKE 3','No save point','12:00 PM'),ch4=('MISTAKE 4','Old docs','3:00 PM'),ch5=('MISTAKE 5','Keys in the browser','5:45 PM'),ch6=('MISTAKE 6','An open database','8:00 PM'),ch7=('MISTAKE 7','Silent errors','11:30 PM'),dawn=('THE NEXT DAY','What we learned','6:15 AM'))
CS=[l['t0'] for l in L if l['id'][:2]=='ch'];DN=next(l['t0'] for l in L if l['id']=='dawn');RW=next(w[1] for l in L if l['id']=='o4' for w in l['words'] if w[0]=='rewind')
def e3(u): u=min(1,max(0,u));return 1-(1-u)**3
def over(im,ov,y=0,x=0,a=1.):
    h,w=ov.shape[:2];y0,x0=max(0,y),max(0,x);y1,x1=min(H,y+h),min(W,x+w)
    if y1<=y0 or x1<=x0 or a<=0: return
    o=ov[y0-y:y1-y,x0-x:x1-x].astype(np.float32);k=o[...,3:]*(a/255);r=im[y0:y1,x0:x1];im[y0:y1,x0:x1]=(r*(1-k)+o[...,2::-1]*k).astype(np.uint8)
@lru_cache(None)
def card(i):
    a,b,c=CARD[i];CW_=1080;im=Image.new('RGBA',(CW_,470),(0,0,0,0));sh=Image.new('RGBA',im.size,(0,0,0,0));wd=max(F(78).getlength(b),F(52).getlength(a)+120,560)+130;x0,x1=540-wd/2,540+wd/2
    ImageDraw.Draw(sh).rounded_rectangle((x0,112,x1,392),60,fill=(0,0,0,130));im=sh.filter(ImageFilter.GaussianBlur(18));d=ImageDraw.Draw(im)
    d.rounded_rectangle((x0,100,x1,380),60,fill=(16,12,30,240));z=F(52).getlength(a)
    d.rounded_rectangle((540-z/2-46,56,540+z/2+46,150),47,fill=(255,122,58));d.text((540,103),a,font=F(52),fill=(24,10,4),anchor='mm');d.text((540,225),b,font=F(78),fill=(255,255,255),anchor='mm');d.text((540,318),c,font=F(46),fill=(255,190,130),anchor='mm');return np.array(im)
@lru_cache(None)
def bar(n,k):
    im=Image.new('RGBA',(1080,60),(0,0,0,0));d=ImageDraw.Draw(im);w=104;x=(1080-7*w-6*12)/2
    for j in range(7):
        X=x+j*(w+12);d.rounded_rectangle((X-3,21,X+w+3,41),10,fill=(10,8,20,120));d.rounded_rectangle((X,24,X+w,38),7,fill=(255,255,255,90))
        p=1 if j<n else k/20 if j==n else 0
        if p>0: d.rounded_rectangle((X,24,X+max(14,w*p),38),7,fill=(255,122,58,255))
    return np.array(im)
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
        sc=cv2.warpPerspective(src,M,(W,H),flags=cv2.INTER_AREA).astype(np.float32);a=P[...,3:]/255;im=P[...,:3]*a+sc*(1-a)
        a0,a1,b0,b1=g['reg'];rw,rh=round(fr.shape[1]*W/RX),round(fr.shape[0]*H/RY);x0=round(math.floor(a0*RX)*W/RX);y1=H-round(math.floor(b0*RY)*H/RY);y0=y1-rh
        r=cv2.resize(fr,(rw,rh),interpolation=cv2.INTER_CUBIC).astype(np.float32);x1=min(W,x0+rw);yt=max(0,y0);yb=min(H,y1);r=r[yt-y0:yb-y0,:x1-x0];h_,w_=r.shape[:2]
        k=np.ones((h_,w_),np.float32);n=26;rp=np.linspace(0,1,n)
        if x0>2: k[:,:n]*=rp
        if x1<W-2: k[:,-n:]*=rp[::-1]
        if yt>2: k[:n]*=rp[:,None]
        if yb<H-2: k[-n:]*=rp[::-1][:,None]
        k=k[...,None];a=r[...,3:]/255;R=r[...,:3]*a+sc[yt:yb,x0:x1]*(1-a);im[yt:yb,x0:x1]=im[yt:yb,x0:x1]*(1-k)+R*k
        z=1.0+.035*q;im=cv2.warpAffine(im,np.float32([[z,0,W/2*(1-z)],[0,z,H*.42*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    im=np.clip(im,0,255);im=bloom(im)*VG
    if f and u<.12 and sh!=L[max(0,i-1)]['shot'] and l['id'] in('c2','e2','a3'): im=im*(1-.35*(1-u/.12))+255*.35*(1-u/.12)
    if RW<=t<RW+1.1 or CS[0]-.45<=t<CS[0]:
        v=t-RW;o=np.roll(im,int(14*math.sin(t*50)),1);im[...,2]=o[...,2];im[(np.arange(H)+int(t*900))%14<4]*=.72;y=int((t*1700)%(H+200))-100;im[max(0,y):max(0,y+70)]=np.roll(im[max(0,y):max(0,y+70)],60,1)*1.15
    im=np.clip(im,0,255).astype(np.uint8)
    if RW<=t<RW+1.1 or CS[0]-.45<=t<CS[0]: over(im,RWI,40 if WIDE else 330,420 if WIDE else 0)
    if l['id'] in CARD: s=e3(u/.28)-e3((u-(end-l['t0'])+.2)/.2);over(im,card(l['id']),int((250 if WIDE else 210)-90*(1-s)),10 if WIDE else 0,s)
    if CS[0]<=t<DN: n=sum(c<=t for c in CS)-1;e=(CS+[DN])[n+1];over(im,bar(n,int(20*(t-CS[n])/(e-CS[n]))),14 if WIDE else 118,420 if WIDE else 0)
    c=cv2.imread(S+f'cap/{f:05d}.png',-1)
    if c is not None: over(im,c[...,[2,1,0,3]],700 if WIDE else 0,420 if WIDE else 0)
    d=tl['dur']-t
    if d<.25: im=(im*max(0,d/.25)).astype(np.uint8)
    return im
r_=Image.new('RGBA',(1080,200),(0,0,0,0));dd=ImageDraw.Draw(r_);dd.rounded_rectangle((330,20,750,170),50,fill=(16,12,30,220))
for x in (430,520): dd.polygon([(x,95),(x+80,45),(x+80,145)],fill=(255,122,58))
dd.rectangle((630,45,650,145),fill=(255,122,58));RWI=np.array(r_)
RES=os.environ.get('RES','720x1280').split('x');RX,RY=int(int(RES[0])*1.125),int(int(RES[1])*1.125)
if __name__=='__main__':
    if sys.argv[1]=='still':
        for f in sys.argv[2].split(','): cv2.imwrite(f'{sys.argv[3]}/{int(f):05d}.jpg',frame(int(f)))
    else:
        a,b=int(sys.argv[1]),min(N,int(sys.argv[2]));p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 24 -i - -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -preset veryfast -crf 12 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 {sys.argv[3]}'.split(),stdin=subprocess.PIPE)
        for f in range(a,b): p.stdin.write(frame(f).tobytes())
        p.stdin.close();sys.exit(p.wait())
