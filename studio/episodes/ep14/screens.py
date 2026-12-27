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
    im,d=base('Terminal','STEP 1');a=wt(l,'push')-.05;b=wt(l,'out')-.5
    typ(d,(56,250),'$ git push',int((t-a)/.8*11),m(76),WH,t<b)
    if t>b: d.rounded_rectangle((44,400,956,620),28,fill=(36,34,52),outline=(255,190,90),width=6);d.text((84,455),'.gitignore',font=m(56),fill=GY,anchor='lm');d.text((84,555),'.env*',font=m(84),fill=(255,205,130),anchor='lm')
    if t>l['t1']+.1: box(d,670,820,'✓ Secrets stay home',i(76),GR,(28,72,52),(60,200,130))
    return im
def s2(t,l):
    im,d=base('Vercel','STEP 2');a=wt(l,'import')-.1;b=wt(l,'secret')-.1
    d.rounded_rectangle((44,245,956,405),28,fill=(36,34,52));d.text((84,325),'my-app',font=m(68),fill=WH,anchor='lm')
    if t>a: d.rounded_rectangle((610,270,920,380),30,fill='white');d.text((765,325),'Import',font=i(62),fill=(20,20,30),anchor='mm')
    if t>b:
        d.text((60,450),'Environment Variables',font=i(60),fill=GY);d.rounded_rectangle((44,545,956,665),24,fill=(36,34,52),outline=OR,width=6);typ(d,(80,572),'API_KEY',int((t-b)/.6*8),m(60),WH,False)
        if t>b+.6: d.text((520,572),'•'*min(9,int((t-b-.6)/.07)),font=m(60),fill=GR)
    return im
def s3(t,l):
    im,d=base('Vercel','STEP 3');a=wt(l,'deploy');b=wt(l,'real')-.1;q=8 if a<t<a+.18 else 0
    if t<a+.18: d.rounded_rectangle((90+q,330+q,910-q,520-q),50,fill='white');d.text((500,425),'Deploy',font=i(100),fill=(20,20,30),anchor='mm')
    elif t<b: d.text((500,370),'Building...',font=i(88),fill=WH,anchor='mm');d.rounded_rectangle((100,470,900,530),30,fill=(36,34,52));d.rounded_rectangle((100,470,160+740*min(1,(t-a-.18)/max(.2,b-a-.3)),530),30,fill=OR)
    else: d.text((500,320),'✓ Live',font=i(130),fill=GR,anchor='mm');d.rounded_rectangle((44,440,956,600),30,fill=(28,72,52),outline=(60,200,130),width=7);d.text((500,520),'my-app.vercel.app',font=m(76),fill=WH,anchor='mm');d.text((500,700),'Works on any device',font=i(62),fill=GY,anchor='mm')
    return im
def s4(t,l):
    im=Image.new('RGB',(W,H),(24,22,36));d=ImageDraw.Draw(im);a=wt(l,'phone')-.1;b=wt(l,'sign')-.05;e=l['t1']-.1
    d.rounded_rectangle((250,30,750,870),60,fill=(8,8,14),outline=(120,116,150),width=10)
    if t>a:
        d.rounded_rectangle((275,60,725,845),40,fill=(246,244,252));d.text((500,120),'my-app.vercel.app',font=m(40),fill=(110,104,140),anchor='mm');d.text((500,250),'Sign up',font=i(90),fill=(36,30,60),anchor='mm')
        d.rounded_rectangle((310,340,690,440),24,fill='white',outline=(190,184,214),width=5)
        if t>b: d.text((335,390),'ana@example.com'[:int((t-b)/.05)],font=m(38),fill=(36,30,60),anchor='lm')
        d.rounded_rectangle((310,480,690,590),40,fill=(110,80,220));d.text((500,535),'Join',font=i(64),fill='white',anchor='mm')
        if t>e: d.rounded_rectangle((300,650,700,780),30,fill=(210,245,225));d.text((500,715),'✓ Welcome!',font=i(66),fill=(20,120,70),anchor='mm')
    return im
if __name__=='__main__':
    os.makedirs(S+'w/scr',exist_ok=True);N=tl['lines']
    for sh,(n,l) in LN.items():
        a=l['t0'];b=N[n+1]['t0']
        for f in range(int(a*FPS)-3,int(b*FPS)+3): globals()[sh](f/FPS,l).save(S+f'w/scr/{sh}_{f:05d}.png',compress_level=1)
    ims=[Image.open(S+f'w/scr/{sh}_{int((N[n+1]["t0"]-.4)*FPS):05d}.png').resize((500,500)) for sh,(n,l) in LN.items()]
    o=Image.new('RGB',(2000,500));[o.paste(q,(500*j,0)) for j,q in enumerate(ims)];o.save(S+'w/scr.png')
