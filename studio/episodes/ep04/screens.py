import json,os
from PIL import Image,ImageDraw,ImageFont
S=__import__('os').environ['STUDIO_WORK']+'/';F='/usr/share/fonts/opentype/inter/'
import glob
mono=[p for p in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if 'Mono' in p and 'Bold' in p and 'Oblique' not in p and 'Italic' not in p]
MB=next((p for p in mono if 'JetBrains' in p or 'DejaVu' in p),mono[0]);print(MB)
m=lambda z:ImageFont.truetype(MB,z)
i=lambda z:ImageFont.truetype(F+'Inter-ExtraBold.otf',z)
W,H=1000,1000
tl=json.load(open(S+'w/tl.json'));FPS=24
LN={l['shot']:(n,l) for n,l in enumerate(tl['lines']) if l['shot'][0]=='s'}
def wt(l,w,k=0): return [x[1] for x in l['words'] if x[0].lower().strip('.,!?')==w][k]
def base(title,n):
    im=Image.new('RGB',(W,H),(20,19,30));d=ImageDraw.Draw(im)
    d.rectangle((0,0,W,92),fill=(44,41,62))
    for j,c in enumerate([(255,95,87),(254,188,46),(40,200,64)]): d.ellipse((34+j*46,32,62+j*46,60),fill=c)
    d.text((W/2+30,46),title,font=i(36),fill=(200,196,220),anchor='mm')
    if n: d.rounded_rectangle((44,128,300,206),39,fill=(255,122,66));d.text((172,167),n,font=i(44),fill=(30,12,4),anchor='mm')
    return im,d
def typ(d,xy,txt,k,f,col,cur=True,lh=78):
    x,y=xy;c=0;lx=x;ly=y
    for ln in txt.split('\n'):
        s=ln[:max(0,k-c)];d.text((x,y),s,font=f,fill=col)
        if k>=c: lx=x+d.textlength(s,font=f);ly=y
        c+=len(ln);y+=lh
    if cur: d.rectangle((lx+6,ly+2,lx+30,ly+58),fill=(255,122,66))
def row(d,y,h,txt,f,col,bg=None,ol=None):
    d.rounded_rectangle((44,y,956,y+h),26,fill=bg,outline=ol,width=5);d.text((80,y+h/2),txt,font=f,fill=col,anchor='lm')
WH=(245,243,255);GY=(150,146,175);GR=(130,255,180);RD=(255,150,150);OR=(255,122,66)
def box(d,y0,y1,t,f,col,bg,ol=None): d.rounded_rectangle((44,y0,956,y1),30,fill=bg,outline=ol,width=6);d.text((500,(y0+y1)/2),t,font=f,fill=col,anchor='mm',align='center')
def s1(t,l):
    rn=wt(l,'renamed')-.05;px=wt(l,'proxy')-.05;fm=wt(l,'from')-.05;od=wt(l,'old')-.1
    if t<fm:
        im,d=base('Next.js 16','');k=t>rn
        d.text((500,190),'File convention',font=i(56),fill=GY,anchor='mm')
        box(d,270,440,'middleware.ts',m(78),(200,130,140) if k else WH,(72,24,34) if k else (36,34,52))
        if k: d.line((190,358,812,358),fill=(255,110,120),width=10)
        if k: d.text((500,505),'deprecated, renamed to',font=i(50),fill=GY,anchor='mm')
        if t>px: box(d,570,740,'proxy.ts',m(92),GR,(28,72,52),(60,200,130))
        return im
    im,d=base('AI, from memory','');k=int((t-fm)/.9*22)
    d.text((60,140),'middleware.ts',font=m(58),fill=(150,190,255))
    typ(d,(60,250),'export function\n  middleware(req) {',k*2,m(66),WH,t<od,96)
    if t>od: box(d,560,760,'Old file name!',i(92),(255,225,225),(130,28,42),(255,90,100))
    return im
def s2(t,l):
    im,d=base('Terminal','STEP 1');a=wt(l,'npx')-.1;b=wt(l,'sign')-.05;c=wt(l,'pick')-.05;e=l['t1']-.35
    d.text((60,270),'$',font=m(84),fill=OR);typ(d,(130,270),'npx ctx7 setup',int((t-a)/1.3*14),m(84),WH,t<b,100)
    if t>b: row(d,430,130,'✓ Signed in',m(62),GR,(28,72,52)) if t>c-.1 else row(d,430,130,'Sign in...',m(62),WH,(36,34,52),OR)
    if t>c:
        for q,n in enumerate(('Claude Code','Cursor')):
            o=q==0;row(d,600+q*140,120,('› ' if o else '  ')+n+(' ✓' if o and t>e else ''),m(62),WH if o else GY,(60,40,40) if o else (30,28,42),OR if o else None)
    return im
def s3(t,l):
    im,d=base('Claude Code','STEP 2');a=wt(l,'ask')-.1;b=wt(l,'use')-.1
    d.rounded_rectangle((44,250,956,700),34,fill=(36,34,52),outline=OR,width=6)
    typ(d,(84,290),'Protect my\n/dashboard page\nin Next.js 16.',int((t-a)/1.1*39),m(70),WH,t<b,96)
    if t>b: typ(d,(84,585),'use context7',int((t-b)/.7*12),m(78),(255,170,120),True,96)
    return im
def s4(t,l):
    a=wt(l,'read')-.1;c=wt(l,'current')-.1;w_=wt(l,'write')-.25
    if t<w_:
        im,d=base('Claude Code','')
        row(d,140,120,'Context7',i(66),OR,(36,34,52))
        if t>a: row(d,290,120,'Next.js 16 docs',m(66),WH,(52,48,76),OR)
        if t>c:
            q=min(1,(t-c)/.7);d.rounded_rectangle((44,450,956,500),25,fill=(40,38,58));d.rounded_rectangle((44,450,60+896*q,500),25,fill=OR)
            box(d,550,730,'✓ Current docs' if q>=1 else 'Reading...',i(84),GR if q>=1 else WH,(28,72,52) if q>=1 else (36,34,52))
        return im
    im,d=base('proxy.ts','');typ(d,(60,150),'export function\n  proxy(req) {\n  // check login\n}',int((t-w_)/1.0*48),m(76),WH,True,102)
    if t>w_+1.1: box(d,600,780,'✓ Right version',i(88),GR,(28,72,52),(60,200,130))
    return im
if __name__=='__main__':
    os.makedirs(S+'w/scr',exist_ok=True);N=tl['lines']
    for sh,(n,l) in LN.items():
        a=l['t0'];b=N[n+1]['t0']
        for f in range(int(a*FPS)-3,int(b*FPS)+3): globals()[sh](f/FPS,l).save(S+f'w/scr/{sh}_{f:05d}.png',compress_level=1)
    ims=[Image.open(S+f'w/scr/{sh}_{int((N[n+1]["t0"]-.4)*FPS):05d}.png').resize((500,500)) for sh,(n,l) in LN.items()]
    o=Image.new('RGB',(2000,500));[o.paste(q,(500*j,0)) for j,q in enumerate(ims)];o.save(S+'w/scr.png')
