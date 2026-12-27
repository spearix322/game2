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
RW=[('Ana','salary talk'),('Ben','doctor 9 am'),('Cleo','secret gift')]
def note(d,y,k,bg,col=WH):
    d.rounded_rectangle((44,y,956,y+108),24,fill=bg);d.text((80,y+54),RW[k][0],font=m(58),fill=(255,200,120),anchor='lm');d.text((290,y+54),RW[k][1],font=m(58),fill=col,anchor='lm')
def s1(t,l):
    im,d=base('Your app, signed out','');mt=wt(l,'meant')-.1;wo=wt(l,'without')
    d.text((60,130),'Public key',font=i(50),fill=GY)
    row(d,200,120,'sb_publishable_FAKE',m(68),WH,(36,34,52))
    if mt<t<wo: d.rounded_rectangle((44,350,956,480),30,fill=(28,72,52));d.text((500,415),'✓ meant to be public',font=m(62),fill=GR,anchor='mm')
    if t>=wo:
        d.text((60,352),'Table: notes',font=i(50),fill=WH);d.rounded_rectangle((600,346,956,416),30,fill=(150,34,48));d.text((778,381),'RLS is off',font=i(48),fill='white',anchor='mm')
        for k,w in enumerate(('security','it','reads')):
            if t>wt(l,w)-.1: note(d,440+k*124,k,(96,26,38))
        if t>wt(l,'every')+.1: d.text((560,868),'All rows leaked!',font=i(68),fill=RD,anchor='mm')
    return im
def s2(t,l):
    im,d=base('SQL Editor','STEP 1');a=wt(l,'enable')-.1;x='alter table notes\nenable row level\nsecurity;';n=len(x)-2
    typ(d,(60,262),x,int((t-a)/1.6*n),m(74),WH,True,98)
    if t>a+1.9:
        d.rounded_rectangle((44,590,956,840),30,fill=(28,72,52));d.text((500,660),'✓ RLS is on',font=m(76),fill=GR,anchor='mm');d.text((500,775),'No policy yet = no rows',font=i(62),fill=WH,anchor='mm')
    return im
def s3(t,l):
    im,d=base('SQL Editor','STEP 2');a=wt(l,'add')-.1;ow=wt(l,'only')
    if t>ow: d.rounded_rectangle((40,548,960,712),24,fill=(28,92,60))
    x='create policy "own notes"\non notes for select\nto authenticated\nusing (\n  (select auth.uid())\n  = user_id\n);';n=len(x)-6
    typ(d,(60,234),x,int((t-a)/2.0*n),m(58),WH,t<ow,81 if 0 else 80)
    return im
def s4(t,l):
    im,d=base('Test it','STEP 3');a=wt(l,'signed');b=wt(l,'second');c=wt(l,'no')
    if t>a:
        d.text((60,232),'Signed out',font=i(56),fill=GY);d.rounded_rectangle((44,306,956,426),26,fill=(36,34,52));d.text((80,366),'0 rows'if t>a+.4 else '...',font=m(68),fill=WH,anchor='lm')
        if t>a+.55: d.text((920,366),'✓',font=m(84),fill=GR,anchor='rm')
    if t>b:
        d.text((60,456),'Second user: Ben',font=i(56),fill=GY)
        if t>b+.35: note(d,530,1,(36,34,52))
        if t>b+.55: d.text((925,584),'✓',font=m(84),fill=GR,anchor='rm')
    if t>c: d.rounded_rectangle((44,672,956,850),34,fill=(28,92,60));d.text((500,761),"Only Ben's row!",font=m(82),fill=(150,255,195),anchor='mm')
    return im
if __name__=='__main__':
    os.makedirs(S+'w/scr',exist_ok=True);N=tl['lines']
    for sh,(n,l) in LN.items():
        a=l['t0'];b=N[n+1]['t0']
        for f in range(int(a*FPS)-3,int(b*FPS)+3): globals()[sh](f/FPS,l).save(S+f'w/scr/{sh}_{f:05d}.png',compress_level=1)
    ims=[Image.open(S+f'w/scr/{sh}_{int((N[n+1]["t0"]-.4)*FPS):05d}.png').resize((500,500)) for sh,(n,l) in LN.items()]
    o=Image.new('RGB',(2000,500));[o.paste(q,(500*j,0)) for j,q in enumerate(ims)];o.save(S+'w/scr.png')
