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
    sk=wt(l,'skip')-.15;k=wt(l,'talk')-.2;e=l['t1']
    if t<sk:
        im=Image.new('RGB',(W,H),(246,244,252));d=ImageDraw.Draw(im);d.rectangle((0,0,W,110),fill=(214,208,232));d.rounded_rectangle((40,22,960,88),33,fill='white');d.text((80,55),'my-shop.example',font=i(42),fill=(90,84,120),anchor='lm')
        d.text((90,200),'Price',font=i(60),fill=(90,84,120),anchor='lm');d.rounded_rectangle((80,250,920,400),30,fill='white',outline=(60,170,110),width=8);d.text((120,325),'$49',font=i(84),fill=(36,30,60),anchor='lm')
        d.text((90,470),'✓ Checked in the browser',font=i(56),fill=(30,130,80),anchor='lm');d.rounded_rectangle((80,580,920,740),50,fill=(110,80,220));d.text((500,660),'Buy',font=i(84),fill='white',anchor='mm')
        return im
    im,d=base('No browser needed','');typ(d,(60,150),'POST /api/order\n{\n  "price": 0\n}',int((t-k)/1.0*34),m(80),WH,t<e,108)
    if t>e: box(d,640,810,'Order accepted!',i(96),(255,225,225),(130,28,42),(255,90,100))
    return im
def s2(t,l):
    im,d=base('Server','STEP 1');a=wt(l,'describe')-.1
    typ(d,(56,250),'const Order =\n z.object({\n  id: z.string(),\n  quantity: z.number()\n   .int().min(1).max(99)\n })',int((t-a)/1.9*98),m(61),WH,True,96)
    return im
def s3(t,l):
    im,d=base('Server','STEP 2');a=wt(l,'check')-.1;r=wt(l,'reject')-.1
    typ(d,(56,250),'const r =\n Order.safeParse(body)\nif (!r.success)\n return error(400)',int((t-a)/1.2*64),m(66),WH,t<r,98)
    if t>r: box(d,690,850,'✗ 400 Bad Request',i(84),(255,225,225),(130,28,42),(255,90,100))
    return im
def s4(t,l):
    im,d=base('Server','STEP 3');a=wt(l,'look')-.1;b=wt(l,'yourself')-.1;c=wt(l,'never')-.05
    d.rounded_rectangle((44,250,956,450),30,fill=(72,24,34) if t>a else (36,34,52),outline=(255,90,100) if t>c else None,width=8);d.text((84,305),'From the browser',font=i(48),fill=GY,anchor='lm');d.text((84,388),'price: $0',font=m(76),fill=RD if t>a else WH,anchor='lm')
    if t>a: d.line((80,390,500,390),fill=(255,110,120),width=9)
    if t>b: d.rounded_rectangle((44,500,956,700),30,fill=(28,72,52),outline=(60,200,130),width=8);d.text((84,555),'From your database',font=i(48),fill=GY,anchor='lm');d.text((84,638),'price: $49 ✓',font=m(76),fill=GR,anchor='lm')
    return im
if __name__=='__main__':
    os.makedirs(S+'w/scr',exist_ok=True);N=tl['lines']
    for sh,(n,l) in LN.items():
        a=l['t0'];b=N[n+1]['t0']
        for f in range(int(a*FPS)-3,int(b*FPS)+3): globals()[sh](f/FPS,l).save(S+f'w/scr/{sh}_{f:05d}.png',compress_level=1)
    ims=[Image.open(S+f'w/scr/{sh}_{int((N[n+1]["t0"]-.4)*FPS):05d}.png').resize((500,500)) for sh,(n,l) in LN.items()]
    o=Image.new('RGB',(2000,500));[o.paste(q,(500*j,0)) for j,q in enumerate(ims)];o.save(S+'w/scr.png')
