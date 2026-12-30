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
def rows(im,d,t,t0,R,top=190,step=165,f=62):
    for k,(c,x) in enumerate(R):
        U=t-t0-.12*k+.1
        if U>0: Y=top+step*k;d.rounded_rectangle((36,Y-72,964,Y+72),26,fill=GB,outline=GO,width=5);d.text((70,Y),c,font=i(f),fill=GR,anchor='lm');d.text((930,Y),x,font=i(50),fill=WH,anchor='rm')
def center(d,y,x,f,col): d.text((500,y),x,font=f,fill=col,anchor='mm')
def pan(d,y0,y1,ol=OR,bg=PN): d.rounded_rectangle((44,y0,956,y1),30,fill=bg,outline=ol,width=7)
def edit(d,y0,y1,x,u,dur,z,col=WH,lh=None,cur=True):   # typed text in an outlined field
    lh=lh or int(z*1.25);n=x.count('\n')+1;pan(d,y0,y1);typ(d,(88,(y0+y1)//2-(n*lh)//2+int(lh-z)//2-4),x,u,dur,m(z),col,lh,cur)
CL={0:(RD,RB,(255,90,110)),1:(GR,GB,GO),2:(WH,PN,None),3:(WH,(47,107,255),None),4:((24,10,4),OR,None),5:(WH,(200,36,58),WH),6:(GY,PN,None)}
def big(d,U,y0,y1,x,k=1,z=100,mono=False): c,b,o=CL[k];box(d,U,y0,y1,x,(m if mono else i)(z),c,b,o)
def row(d,Y,l,r,U,k=2,f=60,h=66,rf=54,mono=True):
    if U<=0: return
    c,b,o=CL[k];Y+=int(40*(1-e3(U/.22)));d.rounded_rectangle((44,Y-h,956,Y+h),26,fill=b,outline=o,width=6);d.text((82,Y),l,font=(m if mono else i)(f),fill=c,anchor='lm');d.text((920,Y),r,font=i(rf),fill=c if k!=2 else GY,anchor='rm')
def say(d,Y,x,U,z=64,col=GY,mono=False,al='lm',X=60):
    if U>0: d.text((500 if al=='mm' else X,Y),x,font=(m if mono else i)(z),fill=col,anchor=al)
