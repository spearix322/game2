from kit import *
def s_net(t,l):
    im,d=base('Network');a=wt(l,'network');b=wt(l,'biggest')
    for k,(x,r,w,c) in enumerate((('page.html','0.1 s',.08,GO),('style.css','0.1 s',.1,GO),('orders','8.4 s',.95,(240,70,90)),('logo.svg','0.1 s',.07,GO))):
        U=t-a-.12*k
        if U<=0: continue
        Y=150+190*k;h=k==2 and t>b-.05
        if h: d.rounded_rectangle((30,Y-22,970,Y+158),26,fill=RB,outline=(255,90,110),width=7)
        d.text((62,Y+32),x,font=m(62),fill=WH,anchor='lm');d.text((938,Y+32),r,font=i(62),fill=RD if k==2 else GY,anchor='rm');d.rounded_rectangle((62,Y+82,62+max(40,876*w*e3(U/(.9 if k==2 else .2))),Y+122),20,fill=c)
    return im
def s_page(t,l):
    im,d=base('Orders');a=wt(l,'load');b=wt(l,'rest');say(d,190,'Loading',t-l['t0']-.05,64);U=t-a
    n=50000 if U<.25 else int(20+49980*(1-e3((U-.25)/.5)));big(d,t-l['t0']-.05,250,520,f'{n:,}',1 if n<=20 else 0,190);big(d,t-b,620,780,'Load more',3,92);say(d,860,'only when they ask',t-b-.35,62,GY,al='mm');return im
def s_index(t,l):
    im,d=base('SQL');a=wt(l,'add');b=wt(l,'back');edit(d,130,470,'create index\non orders (email);',t-a+.05,1.1,78);u=t-b
    row(d,600,'Before','2.1 s',u+.05,0,70,68,72,False);row(d,775,'After','0.02 s',u-.25,1,70,68,72,False);return im
def s_img(t,l):
    im,d=base('photo.jpg');a=wt(l,'shrink');b=wt(l,'phone');u=e3((t-a-.1)/.6);w=int(820-430*u);h=int(500-262*u);x=500-w//2;y=390-h//2
    d.rounded_rectangle((x,y,x+w,y+h),24,fill=(90,170,255));d.polygon(((x+20,y+h-6),(x+w*.38,y+h*.35),(x+w*.62,y+h-6)),fill=(60,140,90));d.polygon(((x+w*.45,y+h-6),(x+w*.72,y+h*.5),(x+w-20,y+h-6)),fill=(50,115,80));d.ellipse((x+w*.76,y+h*.12,x+w*.88,y+h*.12+w*.12),fill=(255,220,110))
    row(d,740,'4000 px','6 MB',t-l['t0']-.05,0 if t>a else 2,66,64,64,False);row(d,890,'800 px','0.1 MB',t-b+.05,1,66,64,64,False);return im
def s_prompt(t,l):
    im,d=base('Claude Code');a=wt(l,'measure');c=wt(l,'then');pan(d,130,790);typ(d,(88,180),'Measure the\nslowest page first.',t-a+.05,1.2,m(70),WH,115,t<c-.1)
    if t>c-.1: typ(d,(88,500),'Then fix only that.',t-c+.1,.8,m(70),OR,115)
    big(d,t-l['t1']+.2,830,950,'✓ 9 s → 0.8 s',1,74);return im
def s_recap(t,l):
    im,d=base('Fast page checklist');rows(im,d,t,l['t0'],(('Network tab','find the big one'),('20 at a time','not 50,000'),('Index','for search'),('Photos','make them small'),('Measure','then fix')));return im
def draw(sh,t): return globals()[sh](t,LN[sh])
