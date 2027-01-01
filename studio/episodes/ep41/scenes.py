import math,random
from pix import *
SKY=['#2f7fd0','#4a9ce6','#6fbbf2','#9ad6f8','#c4ebfa'];SUN=['#5c2f78','#8a3c82','#c0507a','#ee7a6a','#ffb072'];NI=['#1d1438','#2a1a4a','#3d2460','#5c2f78']
q1b=wt('q1','and');PK=wt('q1','boring')
def sp(ts,g=.56):
    o=[]
    for x in sorted(ts):
        if not o or x-o[-1]>=g: o.append(x)
    return o
def fill(a,b,step): return [a+step*k for k in range(int((b-a)/step)+1)]
r2=lambda w:wt('r2',w)
def r3():   # the gap between bugs shrinks: that IS the speed ramp
    a,b=ID['r3']['t0']+.55,ID['r3']['t1']+.1;o=[];g=.95
    while a<b: o.append(a);a+=g;g=max(.3,g*.8)
    return o
ST_=dict(q1=fill(q1b+.5,ID['q2']['t0']+1,.95),r1=[wt('r1','jump')+.15,wt('r1','delete')-.02+.75],r2=sp([r2('juice'),r2('shake'),r2('particles'),r2('sound'),r2('hit')]),r2m=sp([ID['r2m']['t0']+.3,wt('r2m','good')]),r3=r3())
JUMP=.34
def hop(t,T,top=40):   # height of the hero; it lands on a bug (12 px high) at every T
    B=14;prev=[x for x in T if x<=t];nxt=[x for x in T if x>t];p=prev[-1] if prev else None;n=nxt[0] if nxt else None
    if p is not None and n is not None and n-p<2*JUMP: u=(t-p)/(n-p);return B+4*min(top-B,130*(n-p)**2+8)*u*(1-u)
    if n is not None and n-t<JUMP: u=1-(n-t)/JUMP;return B*u+4*(top-8)*u*(1-u)
    if p is not None and t-p<JUMP: u=(t-p)/JUMP;return B*(1-u)+4*(top-16)*u*(1-u)
    return 0
def world(im,t,x,gy,lvl=2,sky=SKY):
    if lvl==0: R(dr(im),0,0,W,H,'#8b8b90');R(dr(im),0,gy,W,H,'#6f6f75');return
    dith(im,sky,0,gy);d=dr(im)
    if lvl==1: R(d,0,gy,W,H,'#5aa848');R(d,0,gy,W,3,'#86d468');return
    for k in range(5): X=int((k*67-x*.12)%(W+60))-40;Y=70+k*23%60;R(d,X,Y,34,7,'#ffffff');R(d,X+6,Y-4,18,5,'#ffffff');R(d,X+3,Y+7,28,2,'#d4ecf6')
    for k in range(-1,15):
        o=int(x*.25);q=k+o//18;h=22+(q*37)%38;X=k*18-o%18;R(d,X,gy-h-14,17,h+14,'#7fb0c8' if sky is SKY else '#4a2860')
        for j in range(4,h+6,7): R(d,X+3,gy-h-14+j,3,3,'#d8f0f8' if sky is SKY else YE);R(d,X+10,gy-h-14+j,3,3,'#a8d0e0' if sky is SKY else '#7a3c78')
    for k in range(-1,6): X=k*52-int(x*.5)%52;d.ellipse((X,gy-18,X+44,gy+20),fill='#4f9a4a')
    R(d,0,gy,W,H-gy,'#9a5a3a');R(d,0,gy,W,9,'#5aa848');R(d,0,gy,W,3,'#a8e878')
    o=int(x)%24
    for j in range(5): 
        for k in range(-1,10): R(d,k*24-o+(j%2)*12,gy+16+j*26,12,3,'#7d4529');R(d,k*24-o+(j%2)*12+5,gy+24+j*26,4,3,'#b87048')
    for k in range(-1,10): X=k*24-o;R(d,X+5,gy-3,1,3,'#a8e878');R(d,X+7,gy-5,1,5,'#63c74d');R(d,X+9,gy-2,1,2,'#a8e878')
def game(im,t,T,lvl,v=74,gy=226,hx=70,sky=SKY,score=0,near=9,t0=0):
    hits=[x for x in T if x<=t];ago=t-hits[-1] if hits else 9;world(im,t,(t-t0)*v,gy,lvl,sky);d=dr(im)
    for k,x in enumerate(T):
        X=hx+v*(x-t)
        if t<x:
            if X<W+30:
                if lvl==0: R(d,int(X)-14,gy-20,28,20,'#a7a7ad')
                else: put(im,bug(int(t*9+k)%2),X,gy+2,2)
        elif t-x<.22 and lvl: put(im,bug(flat=1),X,gy+2,2)
        elif lvl==0 and X>-30: R(d,int(X)-14,gy-5,28,5,'#a7a7ad')
    y=hop(t,T)
    if lvl==0: R(d,hx-15,int(gy-y-30),30,30,'#c9c9cf')
    else:
        R(d,hx-18,gy+1,36,2,'#3e7a38');sq=.72 if ago<.07 else 1.12 if ago<.16 else 1;put(im,claude(2 if ago<.3 else 0,'^' if ago<.3 else 'o',1 if y>6 else 0,int(t*9)%2+1),hx,gy+4-y,2,sx=2-sq if lvl>1 else 1,sy=sq if lvl>1 else 1)
    if lvl>=2:
        for k,x in enumerate(T):
            if 0<=t-x<.7:
                X=hx-v*(t-x)*.4;burst(im,X,gy-16,t-x,16,seed=k)
                if t-x<.1: d.ellipse((X-26,gy-42,X+26,gy+10),outline='#ffffff',width=3)
                text(im,hx+24,gy-64-30*e3((t-x)/.5),'+100',YE,8,out=K)
        text(im,206,62,f'{score+100*len(hits):05d}',WHT,8,out=K,al='r')
    return ago
def shake(im,ago,a=5):
    if ago>.28: return im
    k=int(ago*30);p=a*(1-ago/.28);o=Image.new('RGBA',im.size,(18,13,28,255));o.paste(im,(int(p*(-1)**k),int(p*.8*(-1)**(k//2+1))));return o
def prompt(im,t,t0,ls,y=72):
    u=t-t0
    if u<0: return
    h=17+12*len(ls);win(im,6,y-int(20*(1-e3(u/.15))),204,h+4,'ASK CLAUDE');k=int(u/.032);yy=y-int(20*(1-e3(u/.15)))
    for j,s in enumerate(ls): q=s[:max(0,k)];text(im,12,yy+18+12*j,q,K if j or 1 else OR);k-=len(s)
def step(im,t,t0,n,s):   # level card, first 0.45 s of every tip
    u=t-t0
    if u>.62: return
    o=int(W*max(0,(u-.44)/.18)**2);d=dr(im);R(d,o,150,W,62,K);R(d,-o,154,W,54,OR);text(im,108-o,160,f'LEVEL {n}',WHT,16,sh=K,al='c');text(im,108+o,187,s,K,8,al='c')
def room(im,t,wall=NI,fl='#4a3a6a'):
    dith(im,wall,0,214);d=dr(im)
    for k in range(40): d.point(((k*89)%W,(k*53)%200),fill='#7a5aa8' if k%3 else YE)
    R(d,0,214,W,H,fl);[R(d,0,214+k*14,W,2,'#5c4a80' if fl=='#4a3a6a' else '#347a3e' if fl=='#3e8948' else '#456a58') for k in range(12)]
def tv(im,x,y,w,h):
    d=dr(im);R(d,x-6,y-6,w+12,h+18,K);R(d,x-4,y-4,w+8,h+14,'#8a5a3a');R(d,x-2,y-2,w+4,h+4,K);R(d,x+w-12,y+h+5,4,3,RED);R(d,x+w-4,y+h+5,4,3,GR)
def conf(im,t,n=50):
    d=dr(im)
    for k in range(n): X=(k*61+12*math.sin(t*3+k))%W;Y=(k*97+t*(70+k%5*18))%H;R(d,int(X),int(Y),3,2 if int(t*6+k)%2 else 3,[RED,YE,GR,BL,'#ff8fb0'][k%5])
FUN=[(0,0),('r1',.0),('r1#delete',.2),('r2#shake',.4),('r2#particles',.5),('r2#sound',.6),('r3#faster',.75),('r4#fix',.9),('r5#play',1.)]
FT=[(ID[a.split('#')[0]]['t0'] if '#' not in a else wt(*a.split('#'))) if isinstance(a,str) else a for a,_ in FUN]
def fun(t):
    k=max(j for j,a in enumerate(FT) if a<=t);p=FUN[k-1][1] if k else 0;return p+(FUN[k][1]-p)*e3((t-FT[k])/.3),t-FT[k]
def hud(im,t):
    p,a=fun(t);y=36;d=dr(im);R(d,8,y-5,200,21,K);R(d,9,y-4,198,19,'#2e2546');z=p<.05 and int(t*4)%2
    text(im,14,y+2,'FUN',RED if z else YE);meter(im,42,y+1,118,p,RED if p<.25 else YE if p<.85 else GR,9);text(im,203,y+2,f'{round(p*100)}%',RED if p<.05 else WHT,al='r')
    if a<.35 and p>.01: [R(d,int(42+118*p+12*a*3*math.cos(k)),int(y+5+12*a*3*math.sin(k)),2,2,WHT) for k in range(8)]
ICO=['SWORD','BOW','AXE','WAND','GUN','BOMB','SPEAR','WHIP','CLUB','DART','HOOK','SPOON']
def draw(t):
    im=Image.new('RGBA',(W,H),K);l=([q for q in L if q['t0']-.05<=t] or L)[-1 if t>.1 else 0];n=l['id'];u=t-l['t0'];m=mouth(l,t);d=dr(im)
    if n=='q1' and t<q1b-.06:
        rays(im,108,150,t,'#3d2460','#5c2f78');conf(im,t,40);b=abs(math.sin(t*9))*6;tv(im,58,62,100,46);g=Image.new('RGBA',(W,H));game(g,t,[t+.4],0,40,150);paste(im,g.crop((14,96,114,142)),58,62);text(im,108,70,'MY GAME',WHT,8,out=K,al='c');put(im,person(max(1,m),'^' if u>.5 else 'O','up'),108,266-b*.6,3)
    elif n=='q1':
        v=t-q1b;game(im,t,ST_['q1'],0,46,226,t0=q1b);text(im,108,76,'GAME 1',"#6f6f75",16,al='c')
        k=int(v*3)%3+1
        for j in range(k): text(im,140+14*j,150-16*j,'z' if j<2 else 'Z',WHT,8+(8 if j else 0),out=K)
        if t>PK-.05: s=back((t-PK)/.18);put(im,person(3 if m==0 else m,'-','down'),150,int(330-70*s)+0,3);
    elif n=='q2':
        if t<wt('q2','zero')-.05:
            room(im,t);a=wt('q2','twelve')
            for k,q in enumerate(ICO):
                s=back((t-a-.06*k)/.15)
                if t>a+.06*k: x,y=10+(k%3)*67,60+(k//3)*32;win(im,x+31-31*s,y+13-13*s,62*s,27*s);text(im,x+31,y+10,q,K,al='c') if s>.9 else None
            put(im,claude(m,'>',0),108,256,3)
        else: rays(im,108,170,t,'#a3242f','#d93a3f');z=back((t-wt('q2','zero'))/.16);text(im,108,66+int(20*(1-z)),'0',WHT,48,out=K,al='c');put(im,claude(m,'>',2),108,256,5)
    elif n=='q3':
        world(im,t,t*40,226,0);B=[('q3','crafting',4,62,130,76,'CRAFTING'),('q3','map',84,104,126,92,'MAP')];put(im,person(m,'O','hold'),60,256,2)
        for a,w,x,y,ww,hh,ti in B:
            s=back((t-wt(a,w)+.08)/.16)
            if t>wt(a,w)-.08:
                win(im,x+ww/2*(1-s),y+hh/2*(1-s),ww*s,hh*s,ti if s>.9 else None,bar='#8a5a3a')
                if s>.9 and ti=='CRAFTING': [R(d,x+8+14*i,y+18+17*j,12,14,'#c9b48a') or R(d,x+10+14*i,y+21+17*j,8,8,['#8a5a3a','#8b8b90',GR,BL,RED][(i*3+j)%5]) for i in range(8) for j in range(3)]
                elif s>.9: R(d,x+4,y+15,ww-8,hh-19,BL);[d.ellipse((x+a_,y+b_,x+a_+c_,y+b_+c_//2),fill='#63c74d') for a_,b_,c_ in((10,22,44),(52,40,58),(18,58,36),(82,20,30))];text(im,x+72,y+46,'X',RED,16)
    elif n=='q4':
        fx=wt('q4',"let's")-.05
        if t<fx: room(im,t);put(im,person(3,'u','head'),56,256,2);put(im,claude(m,'o',2),148,256,3);win(im,22,76,172,40);text(im,108,84,'ASKED FOR MAP:',K,al='c');text(im,108,97,'0 PLAYERS',RED,8,al='c') if t>wt('q4','asked') else None
        else: rays(im,108,160,t,'#c4541c',OR);put(im,claude(m,'>',1),108,256-abs(math.sin((t-fx)*9))*8,5);text(im,108,70,'FIX THE FUN',WHT,16,out=K,al='c')
    elif n=='r1':
        dl=wt('r1','delete');T=ST_['r1'];lv=1;ago=game(im,t,T,lv,74,t0=l['t0'])
        if u>.55: prompt(im,t,l['t0']+.62,['Keep ONE action:','jump on bugs.','Delete the rest.'],58)
        for k,(x,y,w,h,s) in enumerate(((120,112,90,30,'CRAFTING'),(8,118,92,30,'12 WEAPONS'),(128,150,80,30,'BIG MAP'),(10,154,66,28,'SKILLS'))):
            q=t-dl-.08*k
            if q<0: win(im,x,y,w,h,s if len(s)<11 else s[:10],bar='#8a5a3a')
            elif q<.7: burst(im,x+w/2,y+h/2,q,18,('#f6ead2','#8a5a3a','#3a5fb0',RED),30,4,seed=k)
        step(im,t,l['t0'],1,'KEEP ONE ACTION')
    elif n=='r2':
        j=r2('juice');T=ST_['r2'];lv=2 if t>=j else 1;ago=game(im,t,T,lv,78,t0=l['t0']-2)
        if 0<=t-j<.05: R(d,0,0,W,H,'#ffe9a8')
        if u>.55:
            for k,(w,s) in enumerate((('shake','SCREEN SHAKE'),('particles','PARTICLES'),('sound','HIT SOUNDS'))):
                q=t-r2(w)+.05
                if q>0: x=int(-130+138*e3(q/.18));win(im,x,62+22*k,128,19);R(d,x+6,67+22*k,9,9,GR);text(im,x+8,68+22*k,'+',WHT);text(im,x+21,68+22*k,s,K)
        if t>=r2('shake')-.02: im=shake(im,min([t-x for x in T if x<=t] or [9]),6)
        if 0<=t-r2('sound')<1: [text(im,110+22*k,150-int(30*(t-r2('sound')))-8*k,'\u266a' if 0 else ('BAM!','POW!')[k%2],[YE,WHT][k%2],8,out=K) for k in range(2)]
        step(im,t,l['t0'],2,'ADD JUICE')
    elif n=='r2m':
        rays(im,108,150,t,'#2f7fd0','#4a9ce6');conf(im,t);tv(im,58,62,100,46);g=Image.new('RGBA',(W,H));game(g,t,ST_['r2m'],2,78);paste(im,g.crop((20,182,120,228)),58,62);b=abs(math.sin(u*10))*7;put(im,person(max(2,m) if m else 0,'^' if u>.5 else 'O','up'),108,268-b*.6,3)
    elif n=='r3':
        T=ST_['r3'];i=max([k for k,x in enumerate(T) if x<=t] or [0]);g=(T[min(i+1,len(T)-1)]-T[i]) or .3;f=(t-l['t0'])/(l['t1']-l['t0']);v=74
        # bugs keep their rhythm; only the scenery runs faster
        gy=226;bx=90*u+55*u*u;sk=SKY if f<.55 else SUN;world(im,t,bx,gy,2,sk);d=dr(im);hx=70
        for k,x in enumerate(T):
            X=hx+(74+14*k)*(x-t)
            if t<x and X<W+30: put(im,bug(int(t*12+k)%2),X,gy+2,2)
            elif 0<=t-x<.18: put(im,bug(flat=1),X,gy+2,2)
        y=hop(t,T);ago=min([t-x for x in T if x<=t] or [9]);put(im,claude(2 if ago<.3 else 0,'^' if ago<.3 else '>',1 if y>6 else 0,int(t*14)%2+1),hx,gy+4-y,2)
        for k,x in enumerate(T): burst(im,hx-20*(t-x),gy-16,t-x,12,seed=k)
        if f>.5: [R(d,int((k*73-t*900)%(W+60))-30,70+k*17,30,1,WHT) for k in range(9)]
        k=1 if t<wt('r3','little') else 2 if t<wt('r3','every') else 3
        if u>.6: win(im,6,58,204,34);text(im,14,66,'SPEED',K);[R(d,70+26*j,64,22,10,(GR,YE,RED)[j] if j<k else '#c9b89a') for j in range(3)];text(im,152,66,'x'+('1.0','1.5','2.0')[k-1],RED if k>2 else K);text(im,14,79,'EASY' if k<2 else 'FASTER' if k<3 else 'EVERY 10 SECONDS',K)
        im=shake(im,ago,2+k);step(im,t,l['t0'],3,'START EASY')
    elif n=='r4':
        wq=wt('r4','where')-.06;qq=wt('r4','quit')
        if t<wq:
            room(im,t,['#123a3a','#17524e','#1f6b62','#2c8a78'],'#3a5a4a');tv(im,58,60,100,58);g=Image.new('RGBA',(W,H));T=fill(l['t0'],wq+1,.7);game(g,t,T,2,78);paste(im,g.crop((20,170,120,228)),58,58);put(im,person(0,'u','hold','pal'),70,256,3)
            sh=t>wt('r4','nothing')-.1;put(im,person(4 if sh else 1,'O','head' if sh else 'down'),166,256,2)
            if sh: win(im,112,124,98,22);text(im,161,131,'SAY NOTHING',RED,al='c')
        else:
            world(im,t,40,226,2);v=e3((t-wq)/max(.1,qq-wq));X=10+int(v*118);d=dr(im);R(d,150,150,8,78,K);R(d,151,151,6,76,'#8a5a3a');[R(d,142+8*k-(8 if k>2 else 0),222-16*0-k*0,0,0,K) for k in range(0)]
            d.rectangle((138,178,190,227),fill=K);d.rectangle((140,180,188,226),fill='#8b8b90');[R(d,140,180+12*k,48,1,K) for k in range(4)]
            fix=t>wt('r4','fix')-.05
            if fix: d.rectangle((136,150,192,227),fill=None);world(im,t,40,226,2);d=dr(im);d.rectangle((150,206,178,227),fill=K);d.rectangle((152,208,176,226),fill='#8b8b90');burst(im,164,190,t-wt('r4','fix'),22,('#8b8b90','#c9c9cf',WHT),34,4);text(im,108,72,'FIXED!',GR,16,out=K,al='c')
            if not fix: put(im,claude(0,'o' if t<qq else '-',0,int(t*10)%2+1 if t<qq else 0),X,230,2)
            else: f=t-wt('r4','fix');x=min(1,f/.5);put(im,claude(2,'^',1),128+x*62,230-abs(math.sin(x*3.14))*52,2)
            if qq-.05<=t and not fix: win(im,40,62,136,54);text(im,108,74,'PLAYERS QUIT',RED,8,al='c');text(im,108,92,'RIGHT HERE',K,al='c');[R(d,120+k,122+k,17-2*k,1,RED) for k in range(9)];im=shake(im,t-qq,4)
        step(im,t,l['t0'],4,'TEST ON A FRIEND')
    elif n=='r5':
        rays(im,108,150,t,'#265c42','#2f7350');d=dr(im);a,b,c=wt('r5','index.html'),wt('r5','upload'),wt('r5','now')-.05
        if t<c:
            y=int(-44*e3((t-b)/.4)) if t>b else 0
            if t>b: win(im,30,58,156,44,'itch.io',bar='#e0455a');p=e3((t-b-.3)/1.2);meter(im,42,80,132,p,GR);
            s=back((t-wt('r5','zip')+.05)/.2)
            if t>wt('r5','zip')-.05 and t<b+.5:
                Y=150+y;R(d,72,Y,72,62,K);R(d,74,Y+2,68,58,YE);R(d,74,Y+2,30,8,'#c9952a');[R(d,105+(k%2)*4,Y+2+5*k,4,4,K) for k in range(11)];t<b and text(im,108,Y+66,'GAME.ZIP',WHT,8,out=K,al='c')
                if t>a-.05 and t<b: q=e3((t-a)/.25);win(im,58,64+int(20*q)-20,100,46,None);text(im,108,76+int(20*q)-20,'index.html',K,al='c');text(im,108,92+int(20*q)-20,'inside',OR,al='c')
            if t>b+.1: put(im,claude(m,'>',1),108,254,3)
            else: put(im,claude(m,'o',2),36,254,2)
            if t>wt('r5','itch.io'): win(im,30,112,156,46);text(im,108,120,'Kind of project:',K,al='c');R(d,72,133,72,16,GR);text(im,108,137,'HTML',WHT,8,sh=K,al='c')
        else:
            q=back((t-c)/.2);T=fill(c-.2,l['t1']+1,.6);win(im,8,58+int(30*(1-q)),200,176,'your-game.itch.io',bar='#e0455a');g=Image.new('RGBA',(W,H));game(g,t,T,2,78,t0=c-5,score=4200);paste(im,g.crop((14,76,204,234)),13,74+int(30*(1-q)));conf(im,t,30)
        step(im,t,l['t0'],5,'PUBLISH IT')
    elif n=='y1':
        rays(im,108,140,t,'#7d44a8','#9a5cc8');conf(im,t,30);win(im,26,58,164,50,'HIGH SCORES',bar='#a3242f');text(im,36,78,'1 MOM  99900',RED if int(t*6)%2 else K);text(im,36,92,'2 MAX  00300',K);put(im,person(2 if u>.3 else 0,'^','up','mom'),156,268-abs(math.sin(t*9))*4,3);put(im,person(m if m else 3,'O','head'),54,256,2)
    elif n=='y2':
        rays(im,108,150,t,'#c4541c',OR);put(im,claude(m,'^',2),108,256,5)
        if t>wt('y2','hire')-.02: win(im,30,62,156,32);text(im,108,70,'JOB OFFER: MOM',K,al='c');text(im,108,81,'GAME TESTER',OR,al='c')
    else:
        e=l['words'][-1][2]+.25;room(im,t,['#1f5fa8','#2f7fd0','#4a9ce6','#6fbbf2'],'#3e8948');R(dr(im),0,214,W,4,'#a8e878')
        if t<wt('y3','and')-.05 or t>=e:
            win(im,10,58,196,112,'SAVE POINT' if t<e else 'GAME GUIDE')
            for k,s in enumerate(('1 One action','2 Add juice','3 Start easy','4 Test on a friend','5 Zip + itch.io')):
                if t>l['t0']+.1+.13*k: text(im,18,78+18*k,s,K);R(d,192,77+18*k,8,8,GR)
            if t>=e: put(im,claude(0,'^',1),62,274-abs(math.sin(t*6))*5,2);put(im,person(0,'^','up'),150,276,2);int(t*3)%2 and text(im,108,286,'SAVE THIS!',YE,16,out=K,al='c')
            else: put(im,claude(m,'^',1),108,256,3)
        else: put(im,claude(m,'o',2),108,256,5);win(im,10,62,196,32);text(im,108,70,'YOUR GAME IDEA?',K,al='c');text(im,108,82,'_' if int(t*3)%2 else ' ',OR,al='c')
    hud(im,t);caption(im,t,282)
    for a in CUT:
        if 0<=t-a<.1: q=int(10*(1-(t-a)/.1));dd=dr(im);R(dd,0,0,W,q,K);R(dd,0,H-q,W,q,K)
    return im.convert('RGB')
CUT=[q['t0'] for q in L[1:]]
