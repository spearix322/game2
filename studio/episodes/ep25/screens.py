from kit import *
def s_log(t,l):
    im,d=base('Host: logs');a=wt(l,'open');r=wt(l,'first')
    for k,(x,c) in enumerate((('✓ Build finished',GR),('✓ Server started',GR),('✗ API_KEY is not set',RD),('✗ cannot read data',GY),('✗ page crashed',GY))):
        if t>a+.13*k:
            if k==2 and t>r-.05: d.rounded_rectangle((36,462,964,592),24,fill=RB,outline=(255,90,110),width=7)
            d.text((66,220+154*k),x,font=m(66),fill=c,anchor='lm')
    return im
def s_env(t,l):
    im,d=base('Host: environment variables');a=wt(l,'missing');b=wt(l,'add');say(d,185,'Name',t-a,56);
    if t>a: edit(d,230,390,'API_KEY',t-a-.05,.45,86)
    say(d,470,'Value',t-b+.1,56)
    if t>b-.1: edit(d,515,675,'••••••••••••',t-b+.05,.8,86,OR)
    big(d,t-wt(l,'variables')+.05,760,910,'✓ Saved',1,96);return im
def s_deploy(t,l):
    im,d=base('Host: deployments');a=wt(l,'deploy');o=wt(l,'old')-.1;big(d,t-a+.05,150,330,'Redeploy',3,110)
    u=max(0,t-a-.35);d.rounded_rectangle((44,380,956,430),25,fill=PN);d.rounded_rectangle((44,380,44+max(50,int(912*e3(u/1.1))),430),25,fill=GO)
    row(d,560,'New version','key ✓',t-a-1.0,1,68,72,64,False);row(d,740,'Old version','no key ✗',t-o,0,68,72,64,False);return im
def s_list(t,l):
    im,d=base('Claude Code');a=wt(l,'list');b=wt(l,'my');edit(d,130,520,'List every\nenvironment variable\nmy app needs.',t-a+.05,1.7,68,lh=100)
    for k,x in enumerate(('API_KEY','DATABASE_URL','STRIPE_SECRET')): row(d,610+125*k,x,'',t-b-.2-.16*k,1,60,52)
    return im
def s_build(t,l):
    im,d=base('Terminal, at home');edit(d,150,340,'npm run build',t-wt(l,'run')+.05,.6,94);say(d,440,'Checking types...',t-wt(l,'build'),60,GY,True);say(d,540,'Building pages...',t-wt(l,'at'),60,GY,True);big(d,t-wt(l,'first'),650,860,'✓ It builds',1,120);return im
def s_recap(t,l):
    im,d=base('Works online, too');rows(im,d,t,l['t0'],(('Logs','first red line'),('Env variables','add the key'),('Redeploy','after every key'),('Prompt','list what I need'),('npm run build','at home first')));return im
def draw(sh,t): return globals()[sh](t,LN[sh])
