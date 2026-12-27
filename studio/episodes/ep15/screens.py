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
    im,d=base('Claude Code','STEP 1');a=wt(l,'press');p=wt(l,'plan')-.08
    for k,(x,X0,X1) in enumerate((('Shift',90,500),('Tab',560,910))):
        q=10 if any(0<t-a-.25*n<.13 for n in range(4)) and t<p else 0;d.rounded_rectangle((X0,300+q,X1,490+q),34,fill=(60,56,84),outline=OR if q else (120,116,150),width=8);d.text(((X0+X1)//2,395+q),x,font=i(92),fill=WH,anchor='mm')
    if t>p: d.rounded_rectangle((44,600,956,770),30,fill=(28,72,52),outline=(60,200,130),width=8);r_=(150,650,24,72);d.rectangle((110,650,134,720),fill=GR);d.rectangle((152,650,176,720),fill=GR);d.text((215,685),'plan mode on',font=m(82),fill=GR,anchor='lm')
    return im
def s2(t,l):
    im,d=base('Claude Code','STEP 2');a=wt(l,'wrong')-.4
    d.rounded_rectangle((44,245,956,745),30,fill=(36,34,52),outline=OR,width=6);typ(d,(84,280),'What\'s wrong with\nthis idea?\nWhat\'s the simplest\nversion?',int((t-a)/2.4*57),m(74),WH,True,108)
    return im
def s3(t,l):
    im,d=base('Plan','STEP 3');c=wt(l,'cut')-.05;p=wt(l,'approve')-.05
    for k,(x,cut) in enumerate((('Toast bread',0),('Send emails',1),('Login page',1),('Timer',0))):
        Y=285+105*k;z=cut and t>c+.22*(k-1);d.rounded_rectangle((44,Y-45,956,Y+45),22,fill=(72,24,34) if z else (36,34,52));d.text((84,Y),f'{k+1}. {x}',font=i(62),fill=RD if z else WH,anchor='lm')
        if z: d.line((80,Y,560,Y),fill=(255,110,120),width=9);d.text((900,Y),'✗',font=i(62),fill=RD,anchor='mm')
    if t>p: box(d,690,840,'✓ Plan approved',i(84),GR,(28,72,52),(60,200,130))
    return im
def s4(t,l):
    im,d=base('Claude Code','');a=wt(l,'build')-.05;b=wt(l,'test')-.35
    for k,x in enumerate(('toaster.ts','timer.ts')):
        if t>a+.45*k: d.rounded_rectangle((44,170+150*k,956,295+150*k),24,fill=(36,34,52));d.text((84,232+150*k),'+ '+x,font=m(68),fill=GR,anchor='lm')
    if t>b: d.rounded_rectangle((44,520,956,820),30,fill=(36,34,52),outline=OR,width=7);d.text((500,590),'Your turn: test it',font=i(74),fill=WH,anchor='mm');d.rounded_rectangle((230,660,770,780),40,fill=OR);d.text((500,720),'Make toast',font=i(70),fill=(40,20,10),anchor='mm')
    return im
if __name__=='__main__':
    os.makedirs(S+'w/scr',exist_ok=True);N=tl['lines']
    for sh,(n,l) in LN.items():
        a=l['t0'];b=N[n+1]['t0']
        for f in range(int(a*FPS)-3,int(b*FPS)+3): globals()[sh](f/FPS,l).save(S+f'w/scr/{sh}_{f:05d}.png',compress_level=1)
    ims=[Image.open(S+f'w/scr/{sh}_{int((N[n+1]["t0"]-.4)*FPS):05d}.png').resize((500,500)) for sh,(n,l) in LN.items()]
    o=Image.new('RGB',(2000,500));[o.paste(q,(500*j,0)) for j,q in enumerate(ims)];o.save(S+'w/scr.png')
