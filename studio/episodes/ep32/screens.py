from kit import *
def s_where(t,l):
    im,d=base('Where is the fix?');a=wt(l,'fix');b=wt(l,'not');row(d,300,'server.ts','fix here ✓',t-a,1,84,110,66);row(d,600,'page.tsx','not here ✗',t-b,0,84,110,66);return im
def s_allow(t,l):
    im,d=base('server.ts');a=wt(l,'tell');say(d,190,'Allow this address:',t-a+.05,62);edit(d,250,560,'Access-Control-\nAllow-Origin:',t-a,1.3,84);big(d,t-wt(l,'yours')+.05,610,800,'https://myapp.com',1,82,True);say(d,880,'exact, with https',t-wt(l,'yours')-.25,56,GY,al='mm');return im
def s_star(t,l):
    im,d=base('server.ts');a=wt(l,'star');b=wt(l,'star',1);say(d,185,'Allow-Origin:',t-l['t0']-.05,64,GY,True);big(d,t-a,240,500,'*',0,260,True);big(d,t-b,590,800,'EVERYBODY',5,130);say(d,880,'fine only for public data',t-b-.35,58,GY,al='mm');return im
def s_own(t,l):
    im,d=base('The way around');b=wt(l,'backend')
    for k,(x,c,U) in enumerate((('Your page',2,t-l['t0']-.05),('Your backend',4,t-b+.05),('Their server',2,t-wt(l,'asks')+.05))):
        big(d,U,160+260*k,330+260*k,x,c,88)
        if k and U>.1: y=330+260*(k-1);d.line((500,y+8,500,y+58),fill=GO,width=18);d.polygon(((455,y+48),(545,y+48),(500,y+88)),fill=GO)
    return im
def s_prompt(t,l):
    im,d=base('Claude Code');a=wt(l,'fix');c=wt(l,'allow');pan(d,130,790);typ(d,(88,180),'Fix CORS on\nthe server.',t-a+.05,1.0,m(88),WH,125,t<c-.1)
    if t>c-.1: typ(d,(88,480),'Allow only\nmy domain.',t-c+.1,.9,m(88),OR,125)
    big(d,t-l['t1']+.2,830,950,'✓ 200 OK',1,78,True);return im
def s_recap(t,l):
    im,d=base('CORS, solved');rows(im,d,t,l['t0'],(('Fix it on','the server'),('Allow','your address'),('No star *','for private data'),('Not yours?','use your backend'),('Prompt','only my domain')));return im
def draw(sh,t): return globals()[sh](t,LN[sh])
