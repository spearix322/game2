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
    im,d=base('Terminal','STEP 1');a=wt(l,'add')-.2;c=wt(l,'commit')-.2;v=wt(l,'save')-.05
    typ(d,(60,260),'$ git add .',int((t-a)/.5*11),m(80),WH,t<c,100)
    if t>c: typ(d,(60,390),'$ git commit -m\n  "login works"',int((t-c)/.7*31),m(80),WH,t<v,104)
    if t>v: box(d,660,830,'✓ Saved',i(104),GR,(28,72,52),(60,200,130))
    return im
def s2(t,l):
    im,d=base('Terminal','STEP 2');b=wt(l,'broke')-.1;r=wt(l,'restore')-.25;k=wt(l,'back')-.1
    if t>b: box(d,250,390,'✗ App is broken' if t<k else '✓ App works again',i(80),RD if t<k else GR,(72,24,34) if t<k else (28,72,52),(255,90,100) if t<k else (60,200,130))
    if t>r: typ(d,(60,450),'$ git restore .',int((t-r)/.7*15),m(84),WH,True,100)
    if t>r+.9: d.text((500,660),'Careful: edits you did',font=i(58),fill=(255,200,120),anchor='mm');d.text((500,735),'not commit are gone',font=i(58),fill=(255,200,120),anchor='mm')
    return im
def s3(t,l):
    im,d=base('Claude Code','');a=wt(l,'/rewind')-.05;p=wt(l,'pick')-.05;e=wt(l,'prompt')-.05
    d.rounded_rectangle((44,140,956,260),28,fill=(36,34,52),outline=OR if t<p else None,width=6);typ(d,(84,156),'> /rewind',int((t-a)/.5*9),m(76),WH,t<p)
    if t>p:
        for q,n in enumerate(('Add login page','Fix the header','Redesign it all')):
            o=(q==1 and t>e) or (q==2 and t<=e);row(d,310+q*150,125,('› ' if o else '  ')+n,m(64),WH if o else GY,(60,40,40) if o else (30,28,42),OR if o else None)
    if t>e+.15: d.text((500,820),'Restore code',font=i(70),fill=GR,anchor='mm')
    return im
if __name__=='__main__':
    os.makedirs(S+'w/scr',exist_ok=True);N=tl['lines']
    for sh,(n,l) in LN.items():
        a=l['t0'];b=N[n+1]['t0']
        for f in range(int(a*FPS)-3,int(b*FPS)+3): globals()[sh](f/FPS,l).save(S+f'w/scr/{sh}_{f:05d}.png',compress_level=1)
    ims=[Image.open(S+f'w/scr/{sh}_{int((N[n+1]["t0"]-.4)*FPS):05d}.png').resize((500,500)) for sh,(n,l) in LN.items()]
    o=Image.new('RGB',(2000,500));[o.paste(q,(500*j,0)) for j,q in enumerate(ims)];o.save(S+'w/scr.png')
