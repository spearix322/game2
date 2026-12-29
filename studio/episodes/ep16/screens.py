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
def cmd(d,x,u,dur=.55): d.rounded_rectangle((44,130,956,290),28,fill=PN,outline=OR,width=6);typ(d,(90,160),'> '+x,u,dur,m(94),WH)
def tog(d,Y,on,x=850): d.rounded_rectangle((x-62,Y-34,x+62,Y+34),34,fill=GO if on else (84,80,108));X=x+28 if on else x-28;d.ellipse((X-26,Y-26,X+26,Y+26),fill=WH)
def s_usage(t,l):
    im,d=base('Claude Code');a=wt(l,'/usage');s=wt(l,'see');e=wt(l,'eating');cmd(d,'/usage',t-a+.05)
    if t>a+.6:
        u=e3((t-a-.6)/.5);d.text((60,370),'Session limit',font=i(58),fill=WH,anchor='lm');d.rounded_rectangle((44,415,956,475),30,fill=(50,46,70));d.rounded_rectangle((44,415,44+max(60,912*u),475),30,fill=(240,70,90))
    for k,(x,v) in enumerate((('MCP tools',.86),('Subagents',.4),('Skills',.18))):
        U=t-s-.14*k
        if U>0:
            Y=570+130*k;h=k==0 and t>e-.05;d.rounded_rectangle((44,Y-56,956,Y+56),24,fill=RB if h else PN,outline=(255,90,110) if h else None,width=7);d.text((80,Y),x,font=i(58),fill=RD if h else WH,anchor='lm');d.rounded_rectangle((480,Y-20,480+max(40,430*v*e3(U/.5)),Y+20),20,fill=(240,70,90) if h else (120,116,160))
    return im
def s_mcp(t,l):
    im,d=base('Claude Code');a=wt(l,'/mcp');o=wt(l,'turn');cmd(d,'/mcp',t-a+.05,.4)
    for k,x in enumerate(('github','calendar','weather','spotify','toaster')):
        U=t-a-.45-.07*k
        if U>0: Y=375+122*k;on=k==0 or t<o+.1*k;d.rounded_rectangle((44,Y-52,956,Y+52),22,fill=(GB if k==0 else PN) if on else (30,28,42));d.text((84,Y),x,font=m(68),fill=(GR if k==0 else WH) if on else (110,106,132),anchor='lm');tog(d,Y,on)
    return im
def s_clear(t,l):
    im,d=base('Claude Code');a=wt(l,'/clear');o=wt(l,'old');f=wt(l,'files')-.2
    for k in range(7):
        v=max(0,t-o-.04*k);X=int(1100*v*v*14)
        if X<1000:
            y=350+88*k;w=(700,520,790,430,650,560,740)[k];r=k%2;x0=(956-w if r else 44)+X;d.rounded_rectangle((x0,y,x0+w,y+70),24,fill=(58,52,88) if r else PN);d.rounded_rectangle((x0+34,y+28,x0+w-60,y+42),7,fill=GY)
    if t>a-.1: cmd(d,'/clear',t-a+.05)
    for k,x in enumerate(('menu.tsx','cart.tsx','CLAUDE.md')): box(d,t-f-.13*k,420+165*k,560+165*k,x+' ✓',m(74),GR,GB,GO)
    return im
def s_compact(t,l):
    im,d=base('Claude Code');a=wt(l,'/compact');o=wt(l,'keep');q=e3((t-o)/.45) if t>o else 0
    if q<1:
        for k in range(9):
            y=340+70*k;y=y+(560-y)*q;w=(700,520,790,430,650,560,740,600,480)[k];r=k%2;x0=956-w if r else 44;h=56*(1-.7*q);d.rounded_rectangle((x0,y,x0+w,y+h),18,fill=(58,52,88) if r else PN);d.rounded_rectangle((x0+30,y+h*.4,x0+w-50,y+h*.6),4,fill=GY)
    if t>a-.1: cmd(d,'/compact',t-a+.05)
    if q>.6:
        box(d,t-o-.15,400,860,'',m(10),WH,GB,GO);d.text((500,490),'Short summary',font=i(82),fill=GR,anchor='mm')
        for k,x in enumerate(('- toast shop','- blue buttons','- next: checkout')): d.text((110,590+88*k),x,font=m(62),fill=WH,anchor='lm') if t>o+.3+.12*k else 0
    return im
def s_model(t,l):
    im,d=base('Claude Code');a=wt(l,'/model');s=wt(l,'smaller')-.1;b=wt(l,'big')-.1;cmd(d,'/model',t-a+.05)
    for k,(x,y,c,on) in enumerate((('Sonnet','easy jobs',GR,s<=t<b),('Opus','hard bugs',(255,190,120),t>=b))):
        U=t-a-.6-.12*k
        if U>0: Y=350+290*k;d.rounded_rectangle((44,Y,956,Y+250),34,fill=(GB if k==0 else (84,48,26)) if on else PN,outline=(GO if k==0 else OR) if on else None,width=9);d.text((96,Y+88),('› ' if on else '  ')+x,font=m(92),fill=c if on else WH,anchor='lm');d.text((206,Y+182),y,font=i(62),fill=WH if on else GY,anchor='lm')
    return im
def s_recap(t,l):
    im,d=base('Make your limit last')
    for k,(c,x) in enumerate((('/usage','see what eats it'),('/mcp','tools off'),('/clear','new task'),('/compact','long chat'),('/model','easy job'))):
        U=t-l['t0']-.12*k+.1
        if U>0: Y=190+165*k;d.rounded_rectangle((36,Y-72,964,Y+72),26,fill=GB,outline=GO,width=5);d.text((70,Y),c,font=m(70),fill=GR,anchor='lm');d.text((930,Y),x,font=i(52),fill=WH,anchor='rm')
    return im
def draw(sh,t): return globals()[sh](t,LN[sh])
if __name__=='__main__':
    N=tl['lines'];ks=[(s,LN[s]) for s in LN];o=Image.new('RGB',(9*330,4*330))
    for j,(s,l) in enumerate(ks):
        for r_,q in enumerate((.5,.98)): o.paste(draw(s,l['t0']+(l['t1']-l['t0']+.2)*q).resize((324,324),3),((j%9)*330,(r_+2*(j//9))*330))
    o.save(S+'w/scr.png')
