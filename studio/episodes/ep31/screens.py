from kit import *
import math
def s_guard(t,l):
    im,d=base('Sign up');a=wt(l,'put');c=wt(l,'cloudflare');d.rounded_rectangle((44,140,956,260),24,fill=PN);d.text((84,200),'you@email.com',font=i(62),fill=GY,anchor='lm')
    U=t-a-.1
    if U>0:
        y=330+int(40*(1-e3(U/.22)));d.rounded_rectangle((44,y,956,y+220),26,fill=(246,246,250),outline=(200,200,212),width=5);k=t>a+1.1
        d.rounded_rectangle((90,y+62,186,y+158),18,fill=GO if k else (255,255,255),outline=GO if k else (150,150,165),width=8)
        if k: d.line((112,y+112,132,y+134,166,y+86),fill=WH,width=14,joint='curve')
        d.text((230,y+110),'Success!' if k else 'Checking...',font=i(72),fill=(30,30,44),anchor='lm')
    big(d,t-c,640,860,'Turnstile',4,130);return im
def s_server(t,l):
    im,d=base('server.ts');a=wt(l,'check');b=wt(l,'bots');edit(d,140,440,'check = siteverify(\n  token)',t-a+.05,1.0,68);row(d,570,'Human','come in ✓',t-wt(l,'server'),1,76,76,64,False);row(d,755,'Bot','no token ✗',t-b,0,76,76,64,False);return im
def s_limit(t,l):
    im,d=base('Signups, last hour');a=wt(l,'five');n=int(min(7,max(0,(t-a+.05)/.16)))
    for k in range(7):
        x=60+(k%4)*225;y=170+(k//4)*200;ok=k<5
        if k<n: d.rounded_rectangle((x,y,x+195,y+165),30,fill=GB if ok else RB,outline=GO if ok else (255,90,110),width=7);d.text((x+97,y+82),'✓' if ok else '✗',font=m(110),fill=GR if ok else RD,anchor='mm')
    big(d,t-wt(l,'one')+.05,650,860,'5 per hour',4,130);return im
def s_email(t,l):
    im,d=base('Inbox');a=wt(l,'first');c=wt(l,'then');k=t>wt(l,'email')+.1;pan(d,150,600,GY);say(d,240,'Welcome!',t-a+.2,80,WH,X=90)
    d.rounded_rectangle((90,360,910,530),34,fill=GO if k else (47,107,255));d.text((500,445),'✓ Confirmed' if k else 'Confirm my email',font=i(80),fill=(8,40,24) if k else WH,anchor='mm');big(d,t-c,690,870,'Account open',1,100);return im
def s_clean(t,l):
    im,d=base('Users');a=wt(l,'clean');b=wt(l,'delete')
    for k,(x,f) in enumerate((('Anna',0),('xk93_qq',1),('Ben',0),('zz_7741',1),('Mom',0))):
        U=t-a-.08*k;s=f and t>wt(l,'look')+.1
        if f and t>b+.1*k: d.line((60,195+165*k,940,195+165*k),fill=(60,56,76),width=4);continue
        row(d,195+165*k,x,'fake?' if s else 'real' if t>wt(l,'look')+.1 else '',U,0 if s else 2,68,68,62,False)
    return im
def s_recap(t,l):
    im,d=base('Keep the robots out');rows(im,d,t,l['t0'],(('Turnstile','guard the form'),('Server','check the token'),('Limit','5 an hour'),('Email','confirm first'),('Clean up','look, then delete')));return im
def draw(sh,t): return globals()[sh](t,LN[sh])
