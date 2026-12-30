from kit import *
import math
def clk(d,x,y,r,h,mi=0,c=WH,on=True):
    d.ellipse((x-r,y-r,x+r,y+r),fill=PN,outline=c,width=9)
    for k in range(12): a=k*.5236;d.line((x+math.sin(a)*r*.8,y-math.cos(a)*r*.8,x+math.sin(a)*r*.9,y-math.cos(a)*r*.9),fill=GY,width=6)
    a=(h+mi/60)*.5236;d.line((x,y,x+math.sin(a)*r*.5,y-math.cos(a)*r*.5),fill=c,width=15);b=mi*.10472;d.line((x,y,x+math.sin(b)*r*.72,y-math.cos(b)*r*.72),fill=OR,width=9)
def s_utc(t,l):
    im,d=base('Database');a=wt(l,'save');o=wt(l,'one');edit(d,140,400,'remind_at\n2027-02-01T14:00Z',t-a+.05,1.0,70);big(d,t-o+.05,500,780,'UTC',4,220);say(d,860,'the Z means UTC',t-o-.35,60,GY,al='mm');return im
def s_show(t,l):
    im,d=base('One moment, three clocks');a=wt(l,'show')
    for k,(x,h,n) in enumerate(((190,9,'New York'),(500,3,'Warsaw'),(810,11,'Tokyo'))):
        U=t-a-.2*k
        if U>0: r=int(130*e3(U/.25));clk(d,x,330,max(20,r),h);d.text((x,520),n,font=i(52),fill=WH,anchor='mm');d.text((x,590),('9 AM','3 PM','11 PM')[k],font=i(56),fill=OR,anchor='mm')
    big(d,t-wt(l,'their')+.02,690,870,'toLocaleString()',1,84,True);return im
def s_zone(t,l):
    im,d=base('Database');a=wt(l,'save');b=wt(l,'like');say(d,190,'remind',t-a,60,GY,True);edit(d,235,375,'09:00',t-a,.4,96);say(d,450,'zone',t-b+.15,60,GY,True)
    if t>b-.15: edit(d,495,655,'America/New_York',t-b+.1,.7,84,OR)
    big(d,t-l['t1']+.25,740,900,'✓ 9 AM, all year',1,86);return im
def s_dst(t,l):
    im,d=base('Summer time');n=wt(l,'name');p=wt(l,'plain');u=e3((t-wt(l,'moves'))/.5);clk(d,500,240,120,8+u,60*u if u<1 else 0);row(d,500,'New York','9 AM ✓',t-n+.05,1,72,80,68,False);row(d,700,'UTC-5','10 AM ✗',t-p+.05,0,72,80,68,False);return im
def s_test(t,l):
    im,d=base('Settings: time zone');a=wt(l,'set');b=wt(l,'look');row(d,240,'New York','',t-l['t0']-.05,2 if t>wt(l,'tokyo') else 1,76,76,60,False);row(d,410,'Tokyo','✓' if t>wt(l,'tokyo') else '',t-a,1 if t>wt(l,'tokyo') else 2,76,76,84,False);big(d,t-b+.1,560,860,'11 PM ✓',3,180);return im
def s_recap(t,l):
    im,d=base('Right time, everywhere');rows(im,d,t,l['t0'],(('Save','in UTC'),('Show','their time zone'),('Reminders','save the zone name'),('Summer time','names know it'),('Test','pretend: Tokyo')));return im
def draw(sh,t): return globals()[sh](t,LN[sh])
