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
    a=wt(l,'type')-.05;b=wt(l,'scan')-.1;c=wt(l,'write')-.05
    im,d=base('Claude Code','STEP 1')
    d.rounded_rectangle((44,250,956,370),28,fill=(36,34,52),outline=OR if t<b else None,width=6);typ(d,(84,266),'> /init',int((t-a)/.5*7),m(76),WH,t<b)
    if t>b:
        for q,n in enumerate(('package.json','src/','tests/')):
            if t>b+.25*q: d.text((84,430+q*82),('✓ ' if t>b+.25*q+.2 else '· ')+n,font=m(60),fill=GR if t>b+.25*q+.2 else GY)
    if t>c+.3: box(d,700,880,'CLAUDE.md created',i(78),GR,(28,72,52),(60,200,130))
    return im
def s2(t,l):
    im,d=base('CLAUDE.md','STEP 2')
    R=[('which','# Tools','Use pnpm, not npm'),('how','# Tests','Run pnpm test'),('what','# Never touch','db/migrations/')]
    for q,(w_,h,r) in enumerate(R):
        a=wt(l,w_)-.08;y=245+q*220
        if t>a: d.text((64,y),h,font=m(64),fill=OR);typ(d,(64,y+86),'- '+r,int((t-a-.1)/.7*(len(r)+2)),m(68),WH,q==2 or t<wt(l,R[q+1][0])-.08,90)
    return im
def s3(t,l):
    w_=wt(l,'wrong')-.1;a=wt(l,'add')-.05;r=wt(l,'read')-.1
    if t<r:
        im,d=base('Claude Code','STEP 3')
        if t>w_-.35: row(d,250,130,'$ npm install'+(' ✗' if t>w_ else ''),m(68),RD if t>w_ else WH,(72,24,34) if t>w_ else (36,34,52),(255,90,100) if t>w_ else None)
        if t>a: d.rounded_rectangle((44,440,956,740),34,fill=(36,34,52),outline=OR,width=6);typ(d,(84,480),'Use pnpm. Add this\nto CLAUDE.md',int((t-a)/.95*31),m(74),WH,True,110)
        return im
    im,d=base('New session','')
    box(d,150,310,'✓ CLAUDE.md loaded',i(80),GR,(28,72,52),(60,200,130))
    if t>r+.45: row(d,400,130,'$ pnpm install ✓',m(74),GR,(36,34,52))
    return im
if __name__=='__main__':
    os.makedirs(S+'w/scr',exist_ok=True);N=tl['lines']
    for sh,(n,l) in LN.items():
        a=l['t0'];b=N[n+1]['t0']
        for f in range(int(a*FPS)-3,int(b*FPS)+3): globals()[sh](f/FPS,l).save(S+f'w/scr/{sh}_{f:05d}.png',compress_level=1)
    ims=[Image.open(S+f'w/scr/{sh}_{int((N[n+1]["t0"]-.4)*FPS):05d}.png').resize((500,500)) for sh,(n,l) in LN.items()]
    o=Image.new('RGB',(2000,500));[o.paste(q,(500*j,0)) for j,q in enumerate(ims)];o.save(S+'w/scr.png')
