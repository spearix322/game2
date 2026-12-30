from kit import *
def s_cents(t,l):
    im,d=base('Database: price');a=wt(l,"don't");b=wt(l,'save',1);say(d,190,'Not this',t-a+.05,62);big(d,t-a,240,430,'19.99',0,130,True);say(d,550,'This',t-b+.05,62);big(d,t-b,600,860,'1999',1,200,True);return im
def s_show(t,l):
    im,d=base('On the screen');a=wt(l,'put');b=wt(l,'only');edit(d,150,360,'1999 / 100',t-a+.05,.7,110)
    if t>b-.35: d.line((500,390,500,470),fill=OR,width=22);d.polygon(((445,455),(555,455),(500,520)),fill=OR)
    big(d,t-b+.15,560,850,'$19.99',1,190);return im
def s_round(t,l):
    im,d=base('Tax');a=wt(l,'half');b=wt(l,'pick');row(d,240,'Tax','164.5 ¢',t-a+.05,0,84,92,80,False);say(d,430,'One rule:',t-b+.05,62);big(d,t-b,490,690,'Math.round()',4,104,True)
    big(d,t-wt(l,'everywhere')+.05,760,900,'✓ Cart, bill, email',1,76);return im
def s_stripe(t,l):
    im,d=base('Stripe');a=wt(l,'cents');b=wt(l,'two');row(d,260,'You mean','$20.00',t-a,2,76,92,84,False);say(d,440,'You send',t-b+.1,62);edit(d,490,720,'amount: 2000',t-b+.05,.6,100,GR) if t>b-.1 else None;say(d,830,'Yen has no cents: check first',t-b-.7,54,GY,al='mm');return im
def s_prompt(t,l):
    im,d=base('Claude Code');a=wt(l,'find');c=wt(l,'move');pan(d,130,790);typ(d,(88,170),'Find every price\nsaved as a decimal.',t-a+.05,1.4,m(72),WH,110,t<c-.1)
    if t>c-.1: typ(d,(88,510),'Move it to cents.',t-c+.1,.8,m(76),OR,115)
    big(d,t-l['t1']+.2,830,950,'Backup first!',4,74);return im
def s_recap(t,l):
    im,d=base('Never lose a cent');rows(im,d,t,l['t0'],(('Save','cents, not dollars'),('Show','the dot at the end'),('Round','one rule'),('Stripe','$20 = 2000'),('Prompt','find decimals')));return im
def draw(sh,t): return globals()[sh](t,LN[sh])
