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
def grad(w,h,a,b):
    g=Image.linear_gradient('L').resize((w,h));return Image.composite(Image.new('RGB',(w,h),b),Image.new('RGB',(w,h),a),g)
def app(im,x,y,w,h,n):
    p=grad(w,h,(62,12,190),(120,8,175));k=Image.new('L',(w,h),0);ImageDraw.Draw(k).rounded_rectangle((0,0,w-1,h-1),26,fill=255);im.paste(p,(x,y),k);d=ImageDraw.Draw(im)
    d.text((x+w/2,y+h*.27),n,font=i(50),fill='white',anchor='mm');d.text((x+w/2,y+h*.47),'Welcome!',font=i(38),fill=(225,210,255),anchor='mm')
    d.rounded_rectangle((x+34,y+h*.66,x+w-34,y+h*.84),30,fill='white');d.text((x+w/2,y+h*.75),'Get Started',font=i(34),fill=(120,70,230),anchor='mm')
def s1(t,l):
    im,d=base('Made with AI','')
    for q,n in enumerate(('App A','App B','App C')):
        if t>.12+.28*q: app(im,34+q*318,190,296,430,n)
    if t>wt(l,'which')-.05: d.text((500,765),'Which is yours?',font=i(100),fill=(255,200,120),anchor='mm')
    return im
def s2(t,l):
    im,d=base('Terminal','STEP 1');a=wt(l,'paste')-.1;b=wt(l,'/mcp')-.05;c=wt(l,'sign')
    typ(d,(56,250),'claude mcp add\n --transport http\n figma\n https://mcp.figma.com/mcp',int((t-a)/1.0*66),m(57),WH,t<b,96)
    if t>b: d.rounded_rectangle((44,700,480,820),28,fill=(36,34,52),outline=OR,width=6);typ(d,(76,716),'> /mcp',int((t-b)/.35*7),m(70),WH,t<c)
    if t>c: d.rounded_rectangle((510,700,956,820),28,fill=(28,72,52));d.text((733,760),'✓ Signed in',font=i(60),fill=GR,anchor='mm')
    return im
def s3(t,l):
    im=Image.new('RGB',(W,H),(38,38,44));d=ImageDraw.Draw(im);d.rectangle((0,0,W,92),fill=(28,28,32));d.text((500,46),'Figma',font=i(44),fill=(230,230,236),anchor='mm')
    c=wt(l,'copy')-.05;k=wt(l,'link')-.05;n=wt(l,'not')-.05
    for q,(x,col) in enumerate(((60,(255,214,120)),(370,(130,215,190)),(680,(250,170,170)))):
        d.rounded_rectangle((x,190,x+260,560),18,fill=(250,247,240));d.rounded_rectangle((x+24,214,x+236,340),14,fill=col)
        d.rounded_rectangle((x+24,366,x+200,392),12,fill=(70,66,80));d.rounded_rectangle((x+24,410,x+150,432),10,fill=(180,176,186));d.rounded_rectangle((x+24,474,x+236,530),26,fill=(232,98,44))
        if q==1 and t>c-.5: d.rectangle((x-12,178,x+272,572),outline=(60,150,255),width=10);d.text((x+130,146),'Pricing',font=i(46),fill=(110,180,255),anchor='mm')
    if t>c: d.rounded_rectangle((230,630,770,740),28,fill=(60,150,255));d.text((500,685),'Copy link',font=i(64),fill='white',anchor='mm')
    if t>k: d.rounded_rectangle((44,780,956,890),28,fill=(28,72,52));d.text((500,835),'✓ One frame, one link',font=i(64),fill=GR,anchor='mm')
    return im
def s4(t,l):
    a=wt(l,'paste')-.05;b=wt(l,'build')-.05;e=l['t1']+.1
    if t<e:
        im,d=base('Claude Code','STEP 3');d.rounded_rectangle((44,250,956,740),34,fill=(36,34,52),outline=OR,width=6)
        if t>a: d.text((84,290),'figma.com/design/...',font=m(66),fill=(130,190,255))
        typ(d,(84,410),'Build this. Use\nmy components from\nsrc/components/ui',int((t-b)/1.3*50),m(70),WH,t>a,98)
        return im
    im=Image.new('RGB',(W,H),(250,247,240));d=ImageDraw.Draw(im);d.rectangle((0,0,W,92),fill=(226,220,208));d.rounded_rectangle((40,18,960,76),28,fill='white');d.text((80,47),'localhost:3000',font=i(38),fill=(110,100,90),anchor='lm')
    d.rounded_rectangle((60,140,940,440),40,fill=(130,215,190));d.text((500,290),'Your design',font=i(110),fill=(20,70,60),anchor='mm');d.rounded_rectangle((60,490,620,540),24,fill=(70,66,80));d.rounded_rectangle((60,570,460,610),20,fill=(180,176,186));d.rounded_rectangle((60,680,940,810),60,fill=(232,98,44));d.text((500,745),'Start free',font=i(74),fill='white',anchor='mm')
    return im
if __name__=='__main__':
    os.makedirs(S+'w/scr',exist_ok=True);N=tl['lines']
    for sh,(n,l) in LN.items():
        a=l['t0'];b=N[n+1]['t0']
        for f in range(int(a*FPS)-3,int(b*FPS)+3): globals()[sh](f/FPS,l).save(S+f'w/scr/{sh}_{f:05d}.png',compress_level=1)
    ims=[Image.open(S+f'w/scr/{sh}_{int((N[n+1]["t0"]-.4)*FPS):05d}.png').resize((500,500)) for sh,(n,l) in LN.items()]
    o=Image.new('RGB',(2000,500));[o.paste(q,(500*j,0)) for j,q in enumerate(ims)];o.save(S+'w/scr.png')
