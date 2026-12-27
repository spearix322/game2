# monitor screens, 1000x1000; draw(shot,t) -> PIL image
import json,os,glob
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont
S=os.environ['STUDIO_WORK']+'/';F='/usr/share/fonts/opentype/inter/'
mono=[p for p in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if 'Mono' in p and 'Bold' in p and 'Oblique' not in p and 'Italic' not in p]
MB=next((p for p in mono if 'JetBrains' in p or 'DejaVu' in p),mono[0])
@lru_cache(None)
def m(z): return ImageFont.truetype(MB,z)
@lru_cache(None)
def i(z): return ImageFont.truetype(F+'Inter-ExtraBold.otf',z)
W=H=1000
tl=json.load(open(S+'w/tl.json'));LN={l['shot']:l for l in tl['lines'] if l['shot'][:2]=='s_'}
WH=(245,243,255);GY=(150,146,175);GR=(130,255,180);RD=(255,150,150);OR=(255,122,66);PN=(36,34,52);GB=(28,72,52);GO=(60,200,130);RB=(78,24,36)
def wt(l,w,k=0): return [x[1] for x in l['words'] if x[0].lower().strip('.,!?:')==w.strip('.')][k]
def e3(u): u=min(1,max(0,u));return 1-(1-u)**3
def base(title,n=''):
    im=Image.new('RGB',(W,H),(20,19,30));d=ImageDraw.Draw(im)
    for y in range(92,H,4): v=(y-92)/908;d.rectangle((0,y,W,y+4),fill=(int(24-6*v),int(23-6*v),int(40-12*v)))
    d.rectangle((0,0,W,92),fill=(44,41,62))
    for j,c in enumerate([(255,95,87),(254,188,46),(40,200,64)]): d.ellipse((34+j*46,32,62+j*46,60),fill=c)
    d.text((W/2+30,46),title,font=i(38),fill=(200,196,220),anchor='mm');return im,d
def box(d,u,y0,y1,t,f,col,bg,ol=None,x0=44,x1=956,al='mm'):
    if u<=0: return
    s=int(40*(1-e3(u/.22)));y0+=s;y1+=s;d.rounded_rectangle((x0,y0,x1,y1),28,fill=bg,outline=ol,width=6)
    d.text(((x0+x1)//2 if al=='mm' else x0+38,(y0+y1)//2),t,font=f,fill=col,anchor=al,align='center')
def typ(d,xy,txt,u,dur,f,col,lh=92,cur=True):
    if u<0: return
    k=int(min(1,u/dur)*len(txt.replace('\n','')));x,y=xy;c=0;lx,ly=x,y
    for ln in txt.split('\n'):
        s=ln[:max(0,k-c)];d.text((x,y),s,font=f,fill=col)
        if k>=c: lx=x+d.textlength(s,font=f);ly=y
        c+=len(ln);y+=lh
    if cur and (u<dur or int(u*3)%2==0): h=f.size;d.rectangle((lx+6,ly+4,lx+28,ly+h+4),fill=OR)
def s_plan(t,l):
    im,d=base('Claude Code');a=wt(l,'press');p=wt(l,'plan')-.08;r=wt(l,'read')
    for k,(x,X0,X1) in enumerate((('Shift',90,500),('Tab',560,910))):
        q=12 if any(0<t-a-.3*n<.15 for n in range(5)) and t<p else 0;d.rounded_rectangle((X0,190,X1,400),34,fill=(30,28,44));d.rounded_rectangle((X0,170+q,X1,370+q),34,fill=(66,62,92),outline=OR if q else (120,116,150),width=8);d.text(((X0+X1)//2,268+q),x,font=i(96),fill=WH,anchor='mm')
    if t>p: box(d,t-p,470,620,'plan mode on',m(84),GR,GB,GO)
    if t>r: box(d,t-r,670,790,'1. Read the project',i(62),WH,PN,al='lm');box(d,t-r-.75,810,930,'2. Write a plan',i(62),WH,PN,al='lm')
    return im
def s_ask(t,l):
    im,d=base('Plan mode');a=wt(l,"what's");b=wt(l,"what's",1);c=wt(l,'cut');p=wt(l,'approve')
    if t<c-.15:
        d.rounded_rectangle((44,150,956,900),30,fill=PN,outline=OR,width=6);typ(d,(90,210),"What's wrong\nwith this idea?",t-a,1.3,m(88),WH,120,t<b);typ(d,(90,540),"What's the\nsimplest version?",t-b,1.4,m(82),WH,120,t>=b);return im
    for k,(x,cut) in enumerate((('Toast menu',0),('Orders',0),('Live chat',1),('Toast coin',1),('Rocket',1))):
        Y=185+118*k;z=cut and t>c+.3*(k-1.6);d.rounded_rectangle((44,Y-50,956,Y+50),22,fill=RB if z else PN);d.text((84,Y),x,font=i(64),fill=RD if z else WH,anchor='lm');d.text((890,Y),'✗' if z else '✓' if not cut else '',font=m(70),fill=RD if z else GR,anchor='mm')
        if z: d.line((80,Y,80+(d.textlength(x,font=i(64))+8)*e3((t-c-.3*(k-1.6))/.25),Y),fill=(255,110,120),width=9)
    box(d,t-p,750,910,'✓ Plan approved',i(84),GR,GB,GO);return im
def s_build(t,l):
    im,d=base('Toast Club');b=wt(l,'build');y=wt(l,'test')
    for k,x in enumerate(('menu.tsx','cart.tsx','orders.ts')): box(d,t-b-.3*k,130+125*k,240+125*k,'+ '+x,m(68),GR,PN,al='lm')
    if t>y-.1:
        box(d,t-y+.1,530,920,'',i(10),WH,PN,OR);d.text((500,610),'Your turn: test it',font=i(74),fill=WH,anchor='mm');q=1 if t>y+1.0 else 0;d.rounded_rectangle((200,690+6*q,800,850+6*q),44,fill=(47,107,255) if not q else GO);d.text((500,770+6*q),'Buy toast' if not q else '✓ It works',font=i(74),fill=WH,anchor='mm')
    return im
def s_init(t,l):
    im,d=base('Claude Code');a=wt(l,'/init');k0=wt(l,'look');w=wt(l,'write')
    d.rounded_rectangle((44,140,956,300),28,fill=PN,outline=OR,width=6);typ(d,(90,170),'> /init',t-a+.05,.6,m(96),WH)
    for k,x in enumerate(('package.json','src/','tests/')):
        if t>k0+.38*k: d.text((90,375+85*k),'reading '+x,font=m(56),fill=GY,anchor='lm')
    box(d,t-w,640,890,'✓ CLAUDE.md',m(104),GR,GB,GO);return im
def s_rules(t,l):
    im,d=base('CLAUDE.md');R=(('- Buttons are blue',wt(l,'blue')),('- Tests: pnpm test',wt(l,'run')),('- Never touch .env',wt(l,'never')-.3));d.text((70,170),'# Our rules',font=m(80),fill=OR,anchor='lm')
    for k,(x,a) in enumerate(R):
        if t>a-.05: d.rounded_rectangle((44,250+150*k,956,375+150*k),24,fill=PN);typ(d,(84,275+150*k),x,t-a+.05,.7,m(72),WH,cur=t<a+.8)
    a=wt(l,'read')-.1;box(d,t-a,740,910,'Read every session',i(80),GR,GB,GO);return im
def s_commit(t,l):
    im,d=base('Terminal');a=wt(l,'git');b=wt(l,'git',1);s=wt(l,'saving');bo=wt(l,'boss')
    d.text((70,150),'$',font=m(72),fill=OR);typ(d,(140,150),'git add .',t-a+.05,.55,m(72),WH,cur=t<b-.1)
    if t>b-.1: d.text((70,270),'$',font=m(72),fill=OR);typ(d,(140,270),'git commit\n  -m "it works"',t-b+.1,.85,m(72),WH,95,cur=t<s)
    if t>s-.1:
        u=e3((t-s+.1)/1.1);box(d,t-s+.1,530,700,'SAVING…' if u<.98 else '✓ GAME SAVED',m(84),WH if u<.98 else GR,PN if u<.98 else GB,GO);d.rounded_rectangle((44,740,956,790),24,fill=(50,46,70));d.rounded_rectangle((44,740,44+max(50,912*u),790),24,fill=GO)
    if t>bo-.1: d.text((500,880),'Next: BOSS FIGHT',font=m(76),fill=RD if int(t*5)%2 else OR,anchor='mm')
    return im
def s_restore(t,l):
    a=wt(l,'git');c=wt(l,'claude');r=wt(l,'/rewind');bk=wt(l,'back')
    if t<c-.2:
        im,d=base('Terminal');z=t>bk-.5
        d.text((70,150),'$',font=m(76),fill=OR);typ(d,(140,150),'git restore .',t-a+.05,.8,m(76),WH)
        for k,x in enumerate(('menu.tsx','cart.tsx','orders.ts')): Y=310+135*k;g=t>bk-.5+.15*k;d.rounded_rectangle((44,Y,956,Y+115),22,fill=GB if g else RB);d.text((84,Y+57),x,font=m(68),fill=GR if g else RD,anchor='lm');d.text((900,Y+57),'✓' if g else '✗',font=m(70),fill=GR if g else RD,anchor='mm')
        d.text((500,810),'Last commit comes back.',font=i(56),fill=WH,anchor='mm');d.text((500,885),'Unsaved edits are gone.',font=i(56),fill=GY,anchor='mm');return im
    im,d=base('Claude Code');d.rounded_rectangle((44,130,956,280),28,fill=PN,outline=OR,width=6);typ(d,(90,158),'> /rewind',t-r+.05,.6,m(90),WH);e=wt(l,'earlier')
    for k,x in enumerate(('Make the shop','Add a cart','One tiny change')):
        v=t-r-.6-.12*k;g=k==1 and t>e-.05
        if v>0: box(d,v,330+145*k,455+145*k,('› ' if g else '  ')+x,m(62),GR if g else (WH if k<2 else RD),GB if g else PN,GO if g else None,al='lm')
    d.text((500,860),'Does not undo changes made',font=i(50),fill=GY,anchor='mm');d.text((500,920),'by shell commands: use git',font=i(50),fill=GY,anchor='mm');return im
def s_docs(t,l):
    im,d=base('Claude Code');a=wt(l,'context7');c=wt(l,'current');u=wt(l,'use')
    box(d,t-a,130,290,'Context7   ✓ connected',i(66),GR,GB,GO)
    if t>c: box(d,t-c,330,520,'Docs: 2023  →  today',i(70),WH,PN)
    if t>wt(l,'add')-.1: d.rounded_rectangle((44,570,956,910),30,fill=PN,outline=OR,width=6);d.text((90,615),'Add a checkout page.',font=m(64),fill=GY);typ(d,(90,745),'use context7',t-u+.05,.8,m(104),WH)
    return im
def s_version(t,l):
    im,d=base('Claude Code');a=wt(l,'next.js')-.1;b=wt(l,'middleware')-.1;p=wt(l,'proxy')-.1;c=wt(l,'run')
    box(d,t-a,130,270,'I use Next.js 16',i(82),WH,PN,OR)
    if t>b: box(d,t-b,320,450,'middleware.ts',m(76),RD if t>p else WH,RB if t>p else PN)
    if t>p: w=d.textlength('middleware.ts',font=m(76));d.line((500-w/2,388,500-w/2+w*e3((t-p)/.25),388),fill=(255,110,120),width=9);d.text((500,495),'↓',font=m(70),fill=OR,anchor='mm');box(d,t-p-.1,540,670,'proxy.ts',m(84),GR,GB,GO)
    if t>c: box(d,t-c,740,900,'$ pnpm test '+('✓' if t>c+1.3 else '…'),m(80),GR if t>c+1.3 else WH,PN)
    return im
def s_key(t,l):
    im,d=base('DevTools');o=wt(l,'open');n=wt(l,'network');r=wt(l,'read')
    for k,(x,X) in enumerate((('Console',60),('Network',390),('Storage',710))): g=k==1 and t>n;d.text((X,150),x,font=i(58),fill=OR if g else GY,anchor='lm')
    if t>n: d.rectangle((390,190,630,200),fill=OR)
    s=wt(l,'secret');box(d,t-s,250,390,'POST  /v1/chat',m(70),WH,PN,al='lm')
    if t>s: box(d,t-s-.2,430,740,'',m(10),WH,RB,(255,90,110));d.text((90,480),'authorization:',font=m(62),fill=GY) if t>s+.2 else 0;d.text((90,585),'sk-FAKE-T0AST-42',font=m(78),fill=RD) if t>s+.2 else 0
    if t>r-.1: box(d,t-r+.1,790,930,'Anyone can read it',i(76),WH,(170,36,56))
    return im
def s_env(t,l):
    im,d=base('Server');a=wt(l,'revoke');b=wt(l,'new');c=wt(l,'server');e=wt(l,'environment');g=wt(l,'.env')
    box(d,t-a,130,250,'Old key: REVOKED',i(68),RD,RB);box(d,t-b,275,395,'New key: created',i(68),GR,GB)
    if t>c: box(d,t-c,445,680,'',m(10),WH,PN,OR);d.text((84,480),'.env  (server only)',font=m(54),fill=GY);typ(d,(84,570),'AI_KEY=••••••••',t-e+.1,.8,m(80),WH,cur=False)
    if t>g-.1: box(d,t-g+.1,730,920,'.gitignore:  .env ✓',m(72),GR,GB,GO)
    return im
def s_rls(t,l):
    im,d=base('Supabase');a=wt(l,'row')
    for k,x in enumerate(('orders','users','payments')):
        on=t>a+.55*k;Y=130+130*k;d.rounded_rectangle((44,Y,956,Y+112),22,fill=GB if on else PN);d.text((84,Y+56),x,font=m(68),fill=WH,anchor='lm');u=e3((t-a-.55*k)/.2);d.text((640,Y+56),'RLS',font=i(54),fill=GR if on else GY,anchor='lm');d.rounded_rectangle((770,Y+22,910,Y+90),34,fill=GO if on else (90,86,112));X=804+72*u;d.ellipse((X-26,Y+30,X+26,Y+82),fill=WH)
    p=wt(l,'policy')-.1;b=wt(l,'only')
    if t>p: box(d,t-p,560,920,'',m(10),WH,PN,OR);d.text((84,595),'create policy',font=m(66),fill=OR);typ(d,(84,695),'using (auth.uid()\n    = user_id)',t-b+.6,1.3,m(72),WH,100)
    return im
def s_test(t,l):
    im,d=base('Test it like a stranger');a=wt(l,'sign');r=wt(l,'read');b=wt(l,'second');g=wt(l,'try',1)
    box(d,t-a,130,260,'1. Signed out',i(76),WH,PN,al='lm');box(d,t-r,285,455,'0 orders  ✓',i(88),GR,GB,GO)
    box(d,t-b,520,650,'2. Second user',i(76),WH,PN,al='lm');box(d,t-g,675,845,'Only their own  ✓',i(80),GR,GB,GO);return im
def s_price(t,l):
    im,d=base('Checkout');a=wt(l,'price');s=wt(l,'server');c=wt(l,'check',1);k=wt(l,'skip')
    z=t>k-.1;box(d,t-l['t0'],130,290,'Browser says: '+('$0' if z else '$4'),i(76),RD if z else WH,RB if z else PN)
    if t>a: d.text((500,345),'↓',font=m(70),fill=OR,anchor='mm')
    if t>s-.3: box(d,t-s+.3,400,690,'',m(10),WH,PN,OR);d.text((500,465),'Server checks',font=i(70),fill=WH,anchor='mm');d.text((500,585),'my database: $4',font=m(78),fill=GR,anchor='mm')
    if z: box(d,t-k-.45,750,910,'✗ Order refused',i(84),RD,RB,(255,90,110))
    return im
def s_sentry(t,l):
    a=wt(l,'sentry');e=wt(l,'error');c=wt(l,'claude');b=wt(l,'broke')
    if t<c-.1:
        im,d=base('Sentry');box(d,t-a,140,300,'✓ Sentry added',i(80),GR,GB,GO)
        if t>e-.1: box(d,t-e+.1,360,760,'',m(10),WH,RB,(255,90,110));d.text((90,410),'Test error',font=i(80),fill=RD);d.text((90,530),'checkout.ts:42',font=m(68),fill=WH);d.text((90,640),'1 user, just now',font=m(56),fill=GY)
        if t>e+.6: d.text((500,850),'It arrived. It works!',font=i(66),fill=GR,anchor='mm')
        return im
    im,d=base('Claude Code');box(d,t-c+.1,140,290,'Sentry   ✓ connected',i(70),GR,GB,GO)
    d.rounded_rectangle((44,350,956,860),30,fill=PN,outline=OR,width=6);typ(d,(90,420),'What broke\ntoday,\nand why?',t-b+.35,1.4,m(100),WH,135);return im
def s_fix(t,l):
    im,d=base('Claude Code')
    for k,(x,w) in enumerate((('Read the error','error'),('Find the cause','cause'),('You check the fix','fix'),('Save','save'),('Ship it','ship'))): g=k>1;box(d,t-wt(l,w)+.25,125+165*k,270+165*k,('✓ ' )+x,i(74),GR if g else WH,GB if g else PN,GO if g else None,al='lm')
    return im
def s_recap(t,l):
    im,d=base('Toast Club: checklist')
    for k,(x,w) in enumerate((('Plan first','plan'),('Write your rules down','write'),('Save often','save'),('Use fresh docs','use'),('Hide your keys','hide'),('Lock your data','lock'),('Watch for errors','watch'))):
        a=wt(l,w)-.08;on=t>a;Y=122+122*k;d.rounded_rectangle((44,Y,956,Y+106),24,fill=GB if on else PN,outline=GO if on and t<a+1 else None,width=6);d.rounded_rectangle((72,Y+20,138,Y+86),16,fill=GO if on else (70,66,92));d.text((105,Y+54),'✓' if on else str(k+1),font=m(50),fill=(10,40,26) if on else GY,anchor='mm');d.text((175,Y+53),x,font=i(62),fill=WH if on else GY,anchor='lm')
    return im
def draw(sh,t): return globals()[sh](t,LN[sh])
if __name__=='__main__':
    N=tl['lines'];ks=[(s,LN[s]) for s in LN];o=Image.new('RGB',(9*330,4*330))
    for j,(s,l) in enumerate(ks):
        for r_,q in enumerate((.5,.98)): o.paste(draw(s,l['t0']+(l['t1']-l['t0']+.2)*q).resize((324,324),3),((j%9)*330,(r_+2*(j//9))*330))
    o.save(S+'w/scr.png')
