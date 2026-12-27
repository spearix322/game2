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
    im,d=base('Terminal','STEP 1');a=wt(l,'run')-.5;e=l['t1']+.25
    typ(d,(56,260),'$ npx\n  @sentry/wizard@latest\n  -i nextjs',int((t-a)/1.1*36),m(64),WH,t<e,100)
    if t>e: box(d,650,810,'✓ Sentry added',i(92),GR,(28,72,52),(60,200,130))
    return im
def s2(t,l):
    th=wt(l,'throw')-.05;er=wt(l,'error')-.05;se=wt(l,'see')-.05;ok=wt(l,'works')-.05
    if t<se:
        im=Image.new('RGB',(W,H),(246,244,252));d=ImageDraw.Draw(im);d.rectangle((0,0,W,110),fill=(214,208,232));d.rounded_rectangle((30,22,970,88),33,fill='white');d.text((62,55),'localhost:3000/sentry-example-page',font=i(40),fill=(90,84,120),anchor='lm')
        d.text((500,260),'Test page',font=i(100),fill=(36,30,60),anchor='mm');p=t>th;q=8 if th<t<th+.2 else 0
        d.rounded_rectangle((90+q,400+q,910-q,560-q),50,fill=(200,40,60) if p else (110,80,220));d.text((500,480),'Throw error',font=i(80),fill='white',anchor='mm')
        if t>er: d.rounded_rectangle((90,650,910,790),30,fill=(255,214,218));d.text((500,720),'✗ Test error sent',font=i(68),fill=(170,20,40),anchor='mm')
        return im
    im,d=base('Sentry','STEP 2');d.text((60,250),'Issues',font=i(64),fill=GY)
    d.rounded_rectangle((44,350,956,560),30,fill=(72,24,34),outline=(255,90,100),width=8);d.text((84,415),'Example error',font=m(72),fill=(255,225,225),anchor='lm');d.text((84,500),'1 event, just now',font=i(50),fill=RD,anchor='lm')
    if t>ok: box(d,630,790,'✓ It works',i(96),GR,(28,72,52),(60,200,130))
    return im
def s3(t,l):
    im,d=base('Terminal','STEP 3');a=wt(l,'connect')-.05;b=wt(l,'/mcp')-.05;c=wt(l,'sign')
    typ(d,(56,250),'claude mcp add\n --transport http\n sentry\n https://mcp.sentry.dev/mcp',int((t-a)/1.1*66),m(56),WH,t<b,96)
    if t>b: d.rounded_rectangle((44,700,480,820),28,fill=(36,34,52),outline=OR,width=6);typ(d,(76,716),'> /mcp',int((t-b)/.35*7),m(70),WH,t<c)
    if t>c: d.rounded_rectangle((510,700,956,820),28,fill=(28,72,52));d.text((733,760),'✓ Signed in',font=i(60),fill=GR,anchor='mm')
    return im
def s4(t,l):
    im,d=base('Claude Code','');a=wt(l,'what')-.05;r=wt(l,'read')-.05;c=wt(l,'cause')-.1
    d.rounded_rectangle((44,130,956,370),30,fill=(36,34,52),outline=OR if t<r else None,width=6);typ(d,(84,156),'What broke today,\nand why?',int((t-a)/1.1*26),m(72),WH,t<r,96)
    if t>r: d.rounded_rectangle((44,420,956,600),30,fill=(72,24,34));d.text((84,470),'TypeError',font=m(66),fill=RD,anchor='lm');d.text((84,550),'cart is undefined',font=m(60),fill=(255,225,225),anchor='lm')
    if t>c: d.rounded_rectangle((44,650,956,830),30,fill=(28,72,52),outline=(60,200,130),width=6);d.text((84,700),'checkout.ts:42',font=m(68),fill=GR,anchor='lm');d.text((84,780),'Cart loads too late',font=i(54),fill=WH,anchor='lm')
    return im
if __name__=='__main__':
    os.makedirs(S+'w/scr',exist_ok=True);N=tl['lines']
    for sh,(n,l) in LN.items():
        a=l['t0'];b=N[n+1]['t0']
        for f in range(int(a*FPS)-3,int(b*FPS)+3): globals()[sh](f/FPS,l).save(S+f'w/scr/{sh}_{f:05d}.png',compress_level=1)
    ims=[Image.open(S+f'w/scr/{sh}_{int((N[n+1]["t0"]-.4)*FPS):05d}.png').resize((500,500)) for sh,(n,l) in LN.items()]
    o=Image.new('RGB',(2000,500));[o.paste(q,(500*j,0)) for j,q in enumerate(ims)];o.save(S+'w/scr.png')
