from kit import *
def s_hook(t,l):
    im,d=base('How it works');a=wt(l,'webhook')-.4;b=wt(l,'stripe');c=wt(l,'calling')-.1
    box(d,t-l['t0'],150,320,'Success page',i(84),RD if t>a else WH,RB if t>a else PN,(255,90,110) if t>a else None)
    if t>a+.1: v=e3((t-a-.1)/.25);d.line((150,235,150+700*v,235),fill=(255,80,100),width=16)
    box(d,t-b,410,560,'Stripe',i(92),WH,(47,107,255))
    if t>c:
        v=e3((t-c)/.35);d.line((500,570,500,570+105*v),fill=OR,width=22)
        if v>.9: d.polygon(((445,650),(555,650),(500,712)),fill=OR)
        k=(t-c)*2.2%1;d.ellipse((474,566+90*k,526,618+90*k),fill=WH)
    box(d,t-c-.2,720,890,'Your server ✓',i(92),GR,GB,GO);return im
def s_event(t,l):
    im,d=base('webhook.ts');a=wt(l,'listen');c=wt(l,'checkout');z=wt(l,'completed')
    d.rounded_rectangle((44,130,956,600),30,fill=PN,outline=OR,width=7);typ(d,(84,175),'if event is',t-a+.05,.5,m(76),GY,110,t<c-.1)
    if t>c-.1: typ(d,(84,290),'checkout\n .session\n .completed',t-c+.1,1.1,m(84),WH,96)
    box(d,t-z-.2,680,870,'Unlock PRO ✓',i(100),GR,GB,GO);return im
def s_sig(t,l):
    im,d=base('webhook.ts');a=wt(l,'signature');n=wt(l,'nobody')-.1
    d.text((60,185),'Stripe-Signature',font=m(74),fill=WH,anchor='lm');box(d,t-a,260,440,'✓ Real',i(110),GR,GB,GO)
    if t>n: box(d,t-n,540,680,'"Trust me, I paid"',i(80),GY,PN)
    box(d,t-wt(l,'fake')+.05,720,900,'✗ BLOCKED',i(110),WH,(200,36,58),WH);return im
def s_once(t,l):
    im,d=base('webhook.ts');a=wt(l,'same');b=wt(l,'twice');o=wt(l,'only')
    for Y,s,ok,x in((240,a,1,'unlock ✓'),(440,b,0,'skip')):
        if t>s-.1: U=t-s+.1;Y+=int(40*(1-e3(U/.22)));d.rounded_rectangle((44,Y-85,956,Y+85),28,fill=GB if ok else PN,outline=GO if ok else GY,width=6);d.text((84,Y),'evt_123',font=m(80),fill=GR if ok else GY,anchor='lm');d.text((920,Y),x,font=i(72),fill=GR if ok else GY,anchor='rm')
    box(d,t-o+.05,620,860,'ONLY ONCE',i(140),(24,10,4),OR);return im
def s_test(t,l):
    im,d=base('Terminal');a=wt(l,'stripe');s=wt(l,'sends');d.rounded_rectangle((44,130,956,470),28,fill=PN,outline=OR,width=7);typ(d,(84,170),'stripe listen\n --forward-to\n localhost:3000',t-a+.05,1.1,m(74),WH,95)
    if t>s: d.text((60,560),'checkout.session.completed',font=m(56),fill=WH,anchor='lm')
    box(d,t-wt(l,'laptop')+.1,640,860,'[200] OK',m(130),GR,GB,GO);return im
def s_recap(t,l):
    im,d=base('Paid means unlocked');rows(im,d,t,l['t0'],(('Webhook','not the page'),('One event','...completed'),('Signature','no fakes'),('Only once','no doubles'),('stripe listen','test first')));return im
def draw(sh,t): return globals()[sh](t,LN[sh])
