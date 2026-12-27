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
def s1(t,l):
    im,d=base('Terminal','STEP 1');a=wt(l,'open')-.1
    txt='claude mcp add\nplaywright\nnpx\n@playwright/mcp@latest'
    d.text((44,268),'$',font=m(62),fill=(120,230,160));n=len(txt)
    k=int((t-a)/1.7*n);typ(d,(104,268),txt,k,m(62) if 0 else m(58),(245,243,255),True,88)
    if t>a+2.2:
        d.rounded_rectangle((44,700,956,850),30,fill=(28,72,52));d.text((500,775),'✓ playwright added',font=m(54),fill=(130,255,180),anchor='mm')
    return im
def s2(t,l):
    im,d=base('Claude Code','STEP 2');a=wt(l,'start')
    d.text((44,268),'$',font=m(62),fill=(120,230,160));typ(d,(104,268),'claude',int((t-a)/.6*6),m(62),(245,243,255),t<a+.9)
    b=wt(l,'/mcp')
    if t>b-.2:
        d.rounded_rectangle((44,390,956,510),24,outline=(255,122,66),width=5)
        d.text((76,414),'>',font=m(62),fill=(255,122,66));typ(d,(140,414),'/mcp',int((t-b)/.8*4)+1,m(62),(245,243,255))
    if t>wt(l,'check'):
        d.rounded_rectangle((44,560,956,800),30,fill=(36,34,52));d.text((84,590),'playwright',font=m(60),fill=(245,243,255))
        ok=t>wt(l,'connected')
        d.text((84,694),'✓ connected' if ok else '· checking'+'.'*(int(t*6)%4),font=m(60),fill=(130,255,180) if ok else (150,146,175))
    return im
def s3(t,l):
    im,d=base('Claude Code','STEP 3')
    d.text((330,142),'Just ask',font=i(46),fill=(245,243,255))
    for j,(w,s) in enumerate([('open','Open localhost:3000'),('click','Click "Sign up"'),('read','Read the console'),('fix','Fix what breaks')]):
        a=wt(l,w);y=268+j*158;on=t>a-.05
        if on: d.rounded_rectangle((44,y,956,y+130),30,fill=(52,48,76),outline=(255,122,66) if t<a+.9 else (52,48,76),width=5)
        else: d.rounded_rectangle((44,y,956,y+130),30,outline=(48,45,68),width=4)
        if on: d.text((84,y+65),s[:int((t-a+.1)/.55*len(s))+1],font=m(58),fill=(245,243,255),anchor='lm')
    return im
def s4(t,l):
    im=Image.new('RGB',(W,H),(246,244,252));d=ImageDraw.Draw(im)
    d.rectangle((0,0,W,110),fill=(214,208,232));d.rounded_rectangle((40,22,960,88),33,fill='white');d.text((80,55),'localhost:3000',font=i(38),fill=(90,84,120),anchor='lm')
    pg,ck,er,fx,te=wt(l,'page')-.25,wt(l,'click'),wt(l,'error')-.15,wt(l,'fix'),wt(l,'test')
    if t<pg: d.arc((440,440,560,560),t*500%360,t*500%360+270,fill=(255,122,66),width=14);return im
    done=t>te+.45
    d.text((500,210),'My App',font=i(86),fill=(36,30,60),anchor='mm')
    if not done:
        d.rounded_rectangle((120,300,880,400),24,fill='white',outline=(200,194,220),width=4);d.text((160,350),'test@demo.dev',font=i(42),fill=(120,114,150),anchor='lm')
        pr=ck<t<ck+.18 or te+.2<t<te+.38;q=8 if pr else 0
        d.rounded_rectangle((120+q,450+q,880-q,580-q),34,fill=(200,70,30) if pr else (255,112,56));d.text((500,515),'Sign up',font=i(60),fill='white',anchor='mm')
    else:
        d.ellipse((400,320,600,520),fill=(34,180,100));d.line((450,425,488,465,555,380),fill='white',width=24,joint='curve');d.text((500,575),'Signed up!',font=i(64),fill=(24,130,72),anchor='mm')
    d.rectangle((0,660,W,H),fill=(24,22,36));d.text((40,684),'Console',font=i(36),fill=(150,146,175))
    if er<t<fx:
        d.rectangle((0,745,W,870),fill=(92,22,32));d.text((40,808),'✗ signUp is not defined',font=m(52),fill=(255,150,150),anchor='lm')
    elif t>=fx and not done:
        d.rectangle((0,745,W,870),fill=(22,70,48));d.text((40,808),'+ import { signUp }',font=m(52),fill=(150,255,190),anchor='lm')
    elif done: d.text((40,808),'✓ 0 errors',font=m(52),fill=(130,255,180),anchor='lm')
    def e(a,b): u=min(1,max(0,(t-a)/(b-a)));return u*u*(3-2*u)
    u=e(pg+.1,ck);v=e(ck+.4,er+.2);z=e(fx+.3,te+.2)
    x=850+(620-850)*u+(760-620)*v+(620-760)*z;y=280+(530-280)*u+(880-530)*v+(530-880)*z
    if not done: d.polygon([(x+a*1.5,y+b*1.5) for a,b in [(0,0),(0,58),(14,45),(24,68),(35,63),(25,41),(44,41)]],fill=(20,16,34),outline='white',width=4)
    return im
if __name__=='__main__':
    os.makedirs(S+'w/scr',exist_ok=True);N=tl['lines']
    for sh,(n,l) in LN.items():
        a=l['t0'];b=N[n+1]['t0']
        for f in range(int(a*FPS)-3,int(b*FPS)+3): globals()[sh](f/FPS,l).save(S+f'w/scr/{sh}_{f:05d}.png',compress_level=1)
    ims=[Image.open(S+f'w/scr/{sh}_{int((N[n+1]["t0"]-.7 if sh!="s4" else wt(l,"error")+.1)*FPS):05d}.png').resize((500,500)) for sh,(n,l) in LN.items()]
    o=Image.new('RGB',(2000,500));[o.paste(q,(500*j,0)) for j,q in enumerate(ims)];o.save(S+'w/scr.png')
