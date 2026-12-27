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
    im,d=base('Claude Code','STEP 1');a=wt(l,'create')-.5;e=l['t1']+.15
    d.rounded_rectangle((44,245,956,600),30,fill=(36,34,52),outline=OR if t<e else None,width=6)
    typ(d,(84,275),'Create a subagent\ncalled\ncode-reviewer',int((t-a)/1.9*41),m(74),WH,t<e,104)
    if t>e: box(d,650,810,'✓ Subagent created',i(84),GR,(28,72,52),(60,200,130))
    return im
def s2(t,l):
    im,d=base('.claude/agents/code-reviewer.md','STEP 2');a=wt(l,'open')-.1;r=wt(l,'read');c=wt(l,'edit')-.1
    if t>a: d.text((60,240),'---\nname: code-reviewer\ndescription: Reviews\n  code for problems',font=m(56),fill=WH,spacing=16)
    if t>r:
        d.rounded_rectangle((44,555,956,665),22,fill=(110,68,26));x='tools: Read'+(', Grep' if t>wt(l,'grep') else '')+(', Glob' if t>wt(l,'glob') else '');d.text((70,610),x,font=m(56),fill=(255,205,130),anchor='lm')
    if t>c: d.text((60,745),'✓ Can look',font=i(64),fill=GR,anchor='lm');d.text((500,745),'✗ Can\'t edit',font=i(64),fill=RD,anchor='lm')
    return im
def s3(t,l):
    im,d=base('Claude Code','STEP 3');b=wt(l,'use')-.05;p=wt(l,'gets')-.05
    d.rounded_rectangle((44,240,956,480),28,fill=(36,34,52),outline=OR if t<p else None,width=6);typ(d,(80,262),'> Use the\n  code-reviewer agent',int((t-b)/1.3*31),m(66),WH,t<p,100)
    if t>p:
        for k,(x,q,c) in enumerate((('Main chat','builds',(255,150,90)),('Reviewer','checks',(110,170,255)))):
            X=44+470*k;d.rounded_rectangle((X,530,X+442,830),28,fill=(36,34,52),outline=c,width=7);d.text((X+221,630),x,font=i(66),fill=c,anchor='mm');d.text((X+221,735),q,font=i(54),fill=GY,anchor='mm')
    return im
def s4(t,l):
    im,d=base('Claude Code','');p=wt(l,'problems')-.1;c=wt(l,'decide')-.05
    d.text((60,150),'code-reviewer',font=m(64),fill=(130,180,255))
    for k,(x,q) in enumerate((('login.ts:18','Password shown in logs'),('cart.ts:52','Total can be negative'))):
        if t>p+.25*k: Y=255+205*k;d.rounded_rectangle((44,Y,956,Y+180),28,fill=(72,24,34));d.text((84,Y+55),x,font=m(60),fill=RD,anchor='lm');d.text((84,Y+128),q,font=i(52),fill=(255,225,225),anchor='lm')
    if t>c: box(d,690,840,'You decide what to fix',i(68),GR,(28,72,52),(60,200,130))
    return im
if __name__=='__main__':
    os.makedirs(S+'w/scr',exist_ok=True);N=tl['lines']
    for sh,(n,l) in LN.items():
        a=l['t0'];b=N[n+1]['t0']
        for f in range(int(a*FPS)-3,int(b*FPS)+3): globals()[sh](f/FPS,l).save(S+f'w/scr/{sh}_{f:05d}.png',compress_level=1)
    ims=[Image.open(S+f'w/scr/{sh}_{int((N[n+1]["t0"]-.4)*FPS):05d}.png').resize((500,500)) for sh,(n,l) in LN.items()]
    o=Image.new('RGB',(2000,500));[o.paste(q,(500*j,0)) for j,q in enumerate(ims)];o.save(S+'w/scr.png')
