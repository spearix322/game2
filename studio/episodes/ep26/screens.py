from kit import *
def url(d,y,n,U,bad=0): 
    if U<=0: return
    d.rounded_rectangle((44,y,956,y+140),70,fill=PN,outline=(255,90,110) if bad else GY,width=7);s='myapp.com/order/';d.text((90,y+70),s,font=m(68),fill=WH,anchor='lm');d.text((90+d.textlength(s,font=m(68)),y+70),n,font=m(68),fill=OR,anchor='lm')
def s_try(t,l):
    im,d=base('Two test accounts');a=wt(l,'make');o=wt(l,'open');row(d,220,'Account A','order 8',t-a,2,70,72,62,False);row(d,390,'Account B','order 9',t-a-.25,2,70,72,62,False);url(d,530,'8' if t>wt(l,'other')-.1 else '9',t-o);big(d,t-l['t1']+.25,740,900,"B sees A's order!",0,84);return im
def s_check(t,l):
    im,d=base('server.ts');a=wt(l,'does');say(d,190,'order = find(id)',t-l['t0']-.1,72,GY,True);edit(d,270,640,'if order.owner\n is not user:\n  stop',t-a+.05,1.5,86);big(d,t-l['t1']+.35,720,890,'Owner? ✓',1,110);return im
def s_404(t,l):
    im,d=base('Browser');url(d,160,'9',t-l['t0']-.05,1);n=wt(l,'not');U=t-n+.05;big(d,U,380,680,'404',2,230)
    say(d,770,'Not found',U-.15,96,WH,al='mm');return im
def s_ids(t,l):
    im,d=base('Order IDs');a=wt(l,'long');b=wt(l,"they're");row(d,220,'order/9','easy',t-l['t0']-.05,0,70,72,62);row(d,390,'order/f3a9-7c1e','hard',t-a+.05,2,70,72,62);big(d,t-b,560,780,'Still not a lock',0,96);say(d,870,'Links get shared.',t-b-.4,62,GY,al='mm');return im
def s_prompt(t,l):
    im,d=base('Claude Code');a=wt(l,'check');edit(d,130,560,'Check the owner on\nevery route that\ntakes an ID.',t-a+.05,2.1,76,lh=112)
    for k,x in enumerate(('GET /order/:id','PUT /order/:id','DELETE /order/:id')): row(d,650+125*k,x,'✓',t-l['t1']+.55-.14*k,1,60,54,70)
    return im
def s_recap(t,l):
    im,d=base('Logged in is not allowed');rows(im,d,t,l['t0'],(('Test','two accounts'),('Server','check the owner'),('Not theirs?','404 not found'),('Random IDs','help, not a lock'),('Prompt','every route')));return im
def draw(sh,t): return globals()[sh](t,LN[sh])
