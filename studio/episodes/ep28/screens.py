from kit import *
import math
def s_btn(t,l):
    im,d=base('Checkout');a=wt(l,'turn');b=wt(l,'show');off=t>a+.35;d.rounded_rectangle((44,210,956,460),40,fill=(70,67,90) if off else GO);d.text((500,335),'Pay $12' ,font=i(120),fill=GY if off else (8,40,24),anchor='mm')
    if t>b-.05:
        big(d,t-b+.05,560,760,'   Working on it...',2,84)
        for k in range(8): g=(k-int(t*12))%8;A=k*.785;x,y=140+36*math.cos(A),660+36*math.sin(A);d.ellipse((x-9,y-9,x+9,y+9),fill=(255,122,66) if g>4 else (90,86,110))
    return im
def s_key(t,l):
    im,d=base('New order');a=wt(l,'give');b=wt(l,'own');row(d,240,'1 x Pizza','$12',t-a,2,76,84,76,False);say(d,410,'Order key',t-b+.1,62)
    if t>b-.1: edit(d,460,650,'pizza-7f3a9c',t-b+.05,.6,92,OR)
    big(d,t-wt(l,'key')-.1,740,900,'1 order = 1 key',1,92);return im
def s_server(t,l):
    im,d=base('Server');a=wt(l,'same');b=wt(l,'server')
    for k in range(3): row(d,220+155*k,'pizza-7f3a9c','new ✓' if k==0 else 'skip',t-a-.16*k+.05,1 if k==0 else 6,66,64,60)
    big(d,t-wt(l,'i'),660,880,'I have that one!',4,100);return im
def s_stripe(t,l):
    im,d=base('Stripe');a=wt(l,'stripe');b=wt(l,'called');row(d,240,'Charge','$12',t-a,2,80,84,80,False);edit(d,400,690,'Idempotency-Key:\npizza-7f3a9c',t-b+.05,1.1,82);big(d,t-l['t1']+.25,760,910,'✓ Charged once',1,86);return im
def s_test(t,l):
    im,d=base('Checkout');a=wt(l,'click');n=int(min(12,max(0,(t-a)/.11)));k=t>a and int((t-a)/.055)%2==0 and n<12;y=12 if k else 0;d.rounded_rectangle((44,160+y,956,400+y),40,fill=(40,150,95) if k else GO);d.text((500,280+y),'Pay $12',font=i(120),fill=(8,40,24),anchor='mm');row(d,520,'Clicks',str(n),t-a,2,78,72,90,False);big(d,t-wt(l,'angry')+.05,640,880,'1 order ✓',1,140);return im
def s_recap(t,l):
    im,d=base('One click, one order');rows(im,d,t,l['t0'],(('Button','off after 1 click'),('Order key','one per order'),('Server','same key? skip'),('Stripe','Idempotency-Key'),('Test it','click like crazy')));return im
def draw(sh,t): return globals()[sh](t,LN[sh])
