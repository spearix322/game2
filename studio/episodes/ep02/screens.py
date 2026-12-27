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
def dev(d,on):
    d.rectangle((0,92,W,186),fill=(32,30,46))
    for x,n in((150,'Elements'),(440,'Console'),(730,'Network')):
        o=on and n=='Network';d.text((x,139),n,font=i(44),fill=WH if o else GY,anchor='mm')
        if o: d.rectangle((x-105,178,x+105,186),fill=OR)
def s1(t,l):
    dt=wt(l,'devtools')-.1;nw=wt(l,'network')-.05;ky=wt(l,"there's")-.05
    if t<dt:
        im=Image.new('RGB',(W,H),(246,244,252));d=ImageDraw.Draw(im)
        d.rectangle((0,0,W,110),fill=(214,208,232));d.rounded_rectangle((40,22,960,88),33,fill='white');d.text((80,55),'my-app.example',font=i(42),fill=(90,84,120),anchor='lm')
        d.text((500,230),'My AI App',font=i(92),fill=(36,30,60),anchor='mm')
        d.rounded_rectangle((300,350,920,480),50,fill=(255,112,56));d.text((610,415),'Write me a poem',font=i(58),fill='white',anchor='mm')
        d.rounded_rectangle((80,540,760,670),50,fill=(224,219,240));d.text((130,605),'Roses are red'+'.'*(int(t*5)%4),font=i(58),fill=(60,52,90),anchor='lm')
        return im
    im,d=base('DevTools','');dev(d,t>nw)
    if t>nw+.15:
        row(d,226,110,'POST  ai-api.example',m(54),WH,(52,48,76),OR if t<ky else None)
        d.text((60,372),'Request headers',font=i(48),fill=GY)
    if t>nw+.45: d.text((60,452),'Authorization:',font=m(62),fill=WH)
    if t>nw+.45:
        p=t>ky;q=4*abs(np_sin(t*9)) if p else 0
        d.rounded_rectangle((44-q,535-q,956+q,740+q),30,fill=(110,24,36) if p else (36,34,52),outline=(255,90,100) if p else None,width=8)
        d.text((500,634),'Bearer\nsk-FAKE-KEY-123',font=m(76),fill=(255,225,225) if p else GY,anchor='mm',align='center',spacing=14)
    if t>ky+.3: d.text((500,806),'Anyone can read this!',font=i(74),fill=RD,anchor='mm')
    return im
def np_sin(x):
    import math;return math.sin(x)
def s2(t,l):
    im,d=base('API keys','STEP 1');rv=wt(l,'revoke');nw=wt(l,'create');dn=t>rv+.45
    d.rounded_rectangle((44,250,956,540),30,fill=(72,24,34) if dn else (36,34,52));d.text((84,320),'sk-FAKE-KEY-123',font=m(68),fill=(190,130,140) if dn else WH,anchor='lm')
    if dn: d.line((80,322,725,322),fill=(255,110,120),width=9);d.text((84,450),'✗ Revoked',font=m(70),fill=RD,anchor='lm')
    else:
        q=8 if rv+.1<t else 0;d.rounded_rectangle((84+q,395+q,470-q,505-q),30,fill=(190,40,55) if q else (232,66,80));d.text((277,450),'Revoke',font=i(60),fill='white',anchor='mm')
    if t>nw:
        d.rounded_rectangle((44,600,956,890),30,fill=(28,72,52));k=int((t-nw)/.5*15);d.text((84,670),'sk-FAKE-NEW-456'[:k],font=m(68),fill=WH,anchor='lm')
        if t>nw+.6: d.text((84,800),'✓ New key',font=m(70),fill=GR,anchor='lm')
    else: d.rounded_rectangle((44,600,956,890),30,outline=(48,45,68),width=4)
    return im
def s3(t,l):
    im,d=base('Your server','STEP 2');a=wt(l,'call')-.1;b=wt(l,'key')-.1
    d.text((60,240),'app/api/chat/route.ts',font=m(50),fill=(150,190,255))
    typ(d,(60,320),'const key =\n  process.env.AI_KEY',int((t-a)/1.5*31),m(66),WH,t<b,90)
    if t>b:
        d.rounded_rectangle((44,560,956,890),30,fill=(36,34,52),outline=OR,width=5);d.text((84,600),'.env.local',font=m(56),fill=(255,200,120))
        s='AI_KEY=sk-FAKE-NEW-456';k=int((t-b)/1.0*len(s));typ(d,(84,710),s,k,m(62),WH,True,90)
    return im
def s4(t,l):
    k=wt(l,'keep')-.1;c=wt(l,'check')-.1;no=wt(l,'no')-.08
    if t<c:
        im,d=base('.gitignore','STEP 3');typ(d,(60,270),'node_modules',99,m(70),GY,False)
        typ(d,(60,380),'.env*',int((t-k)/.6*5),m(104),WH,True)
        if t>wt(l,'out'): d.rounded_rectangle((44,620,956,790),30,fill=(28,72,52));d.text((500,705),'✓ ignored by git',font=m(70),fill=GR,anchor='mm')
        return im
    im,d=base('DevTools','');dev(d,True)
    row(d,226,110,'POST  /api/chat',m(62),WH,(52,48,76),OR);d.text((60,372),'Request headers',font=i(48),fill=GY)
    if t>c+.35: d.text((60,452),'Content-Type:',font=m(62),fill=WH);d.text((60,540),'application/json',font=m(62),fill=GY)
    if t>no: d.rounded_rectangle((44,680,956,890),36,fill=(28,92,60));d.text((500,785),'✓ No key here',font=m(88),fill=(150,255,195),anchor='mm')
    return im
if __name__=='__main__':
    os.makedirs(S+'w/scr',exist_ok=True);N=tl['lines']
    for sh,(n,l) in LN.items():
        a=l['t0'];b=N[n+1]['t0']
        for f in range(int(a*FPS)-3,int(b*FPS)+3): globals()[sh](f/FPS,l).save(S+f'w/scr/{sh}_{f:05d}.png',compress_level=1)
    ims=[Image.open(S+f'w/scr/{sh}_{int((N[n+1]["t0"]-.4)*FPS):05d}.png').resize((500,500)) for sh,(n,l) in LN.items()]
    o=Image.new('RGB',(2000,500));[o.paste(q,(500*j,0)) for j,q in enumerate(ims)];o.save(S+'w/scr.png')
