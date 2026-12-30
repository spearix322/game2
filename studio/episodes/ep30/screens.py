from kit import *
def s_domain(t,l):
    im,d=base('From:');a=wt(l,'send');b=wt(l,'not');say(d,190,'From',t-a+.1,62);big(d,t-a,240,420,'hi@myapp.com',1,96,True);say(d,540,'Not from',t-b+.05,62);big(d,t-b,590,770,'myapp99@gmail.com',0,70,True);return im
def rec(d,y,n,s,U,k): row(d,y,n,s,U,k,80,76,58,False)
def s_spf(t,l):
    im,d=base('Domain: DNS records');a=wt(l,'three')
    for k,n in enumerate(('SPF','DKIM','DMARC')): rec(d,210+170*k,n,'who may send' if k==0 and t>wt(l,'who')-.05 else '',t-a-.14*k,1 if k==0 and t>wt(l,'spf')-.05 else 2)
    big(d,t-wt(l,'who')+.02,720,890,'✓ My email service',1,76);return im
def s_dkim(t,l):
    im,d=base('DKIM');a=wt(l,'signs');n=wt(l,'nobody');pan(d,150,520,GY)
    for k in range(3): d.rounded_rectangle((90,205+70*k,(760,860,560)[k],235+70*k),14,fill=(84,80,108))
    u=e3((t-a-.05)/.5)
    if t>a+.05:
        P=[(560+int(330*v),455-int(38*abs(math.sin(v*9.5)))) for v in [q/40 for q in range(41)]];d.line(P[:max(2,int(41*u))],fill=OR,width=11,joint='curve')
    big(d,t-n+.05,610,780,'Changed on the way?',2,74);big(d,t-l['t1']+.3,810,950,'Signature breaks',0,78);return im
def s_dmarc(t,l):
    im,d=base('DMARC');a=wt(l,'dmarc');b=wt(l,'fakes');row(d,230,'Real one','inbox ✓',t-a,1,78,80,66,False);row(d,430,'Fake one','?' if t<b else 'spam',t-wt(l,'what')+.05,0 if t>b else 2,78,80,66,False);big(d,t-b-.1,600,780,'p=quarantine',4,96,True);say(d,870,'start with p=none, then go up',t-b-.25,52,GY,al='mm');return im
def s_test(t,l):
    im,d=base('Domain: DNS records');a=wt(l,'three')
    for k,n in enumerate(('SPF','DKIM','DMARC')): rec(d,200+155*k,n,'✓ pasted' if t>wt(l,'paste')+.16*k else 'copy',t-a-.1*k,1 if t>wt(l,'paste')+.16*k else 2)
    big(d,t-wt(l,'test')+.05,650,890,'✓ INBOX',1,140);return im
def s_recap(t,l):
    im,d=base('Out of the spam folder');rows(im,d,t,l['t0'],(('Own domain','not free Gmail'),('SPF','who may send'),('DKIM','signature'),('DMARC','what about fakes'),('Test','mail yourself')));return im
import math
def draw(sh,t): return globals()[sh](t,LN[sh])
