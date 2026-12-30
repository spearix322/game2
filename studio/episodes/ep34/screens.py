from kit import *
def phone(d,x,y,w,h,ok,U=1):
    d.rounded_rectangle((x,y,x+w,y+h),46,fill=(12,11,20),outline=WH,width=9);X=x+26;R=x+w-26
    if ok:
        d.rounded_rectangle((X,y+36,R,y+36+h*.13),16,fill=(59,99,216));d.rounded_rectangle((X,y+h*.23,R,y+h*.52),16,fill=(255,200,61));[d.rounded_rectangle((X,y+h*(.57+.07*k),R-60*k,y+h*(.60+.07*k)),9,fill=(120,116,150)) for k in range(2)];d.rounded_rectangle((X,y+h*.76,R,y+h*.91),20,fill=GO)
    else:
        d.rounded_rectangle((X,y+36,R,y+36+h*.13),16,fill=(59,99,216));d.rounded_rectangle((X+60,y+h*.12,x+w+110,y+h*.42),16,fill=(255,200,61));d.rounded_rectangle((X-10,y+h*.36,R+70,y+h*.43),9,fill=(120,116,150));d.rounded_rectangle((x+w-50,y+h*.55,x+w+170,y+h*.7),20,fill=(240,70,90))
def s_dev(t,l):
    im,d=base('Browser');p=wt(l,'press');c=wt(l,'click');k=14 if 0<t-p-.4<.2 else 0
    if t>p-.1: d.rounded_rectangle((300,190,700,440),34,fill=(30,28,44));d.rounded_rectangle((300,165+k,700,405+k),34,fill=(66,62,92),outline=OR if k else (120,116,150),width=8);d.text((500,285+k),'F12',font=i(130),fill=WH,anchor='mm')
    if t>c-.1:
        on=t>c+.25;d.rounded_rectangle((330,540,670,830),40,fill=OR if on else PN,outline=OR,width=7);f=(24,10,4) if on else WH;d.rounded_rectangle((385,590,540,780),18,outline=f,width=13);d.rounded_rectangle((520,650,620,780),16,fill=OR if on else PN,outline=f,width=13)
    say(d,900,'Mac: Cmd + Option + I',t-p-.6,52,GY,al='mm');return im
def s_wide(t,l):
    im,d=base('Phone view');n=wt(l,'narrow');b=wt(l,'nothing');ok=t>b;u=e3((t-n)/.5);w=int(760-420*u);phone(d,500-w//2-(0 if ok else 40),170,w,560,ok);big(d,t-b,790,930,'No sideways scroll',1,78) if ok else big(d,t-n-.3,790,930,'375 px wide',2,78);return im
def s_tap(t,l):
    im,d=base('Buttons');a=wt(l,'every');b=wt(l,'thumb');u=e3((t-a)/.4)*1.0
    if t<a+.05: d.rounded_rectangle((430,300,570,350),12,fill=(240,70,90));d.text((500,325),'Buy',font=i(32),fill=WH,anchor='mm')
    else: w=int(70+386*u);h=int(25+85*u);d.rounded_rectangle((500-w,325-h,500+w,325+h),40,fill=GO);d.text((500,325),'Buy',font=i(int(32+88*u)),fill=(8,40,24),anchor='mm')
    row(d,590,'Mouse','tiny is ok',t-b+.1,2,76,76,60,False);row(d,775,'Thumb','44 px or more',t-b-.05,1,76,76,60,False);return im
def s_prompt(t,l):
    im,d=base('Claude Code');a=wt(l,'make');c=wt(l,'then');pan(d,130,790);typ(d,(88,170),'Make every page\nwork on a phone\nfirst.',t-a+.05,1.4,m(80),WH,115,t<c-.1)
    if t>c-.1: typ(d,(88,570),'Then on a big\nscreen.',t-c+.1,.8,m(80),OR,100)
    big(d,t-l['t1']+.2,830,950,'✓ Phone first',1,74);return im
def s_real(t,l):
    im,d=base('Real phone, one hand');phone(d,120,160,380,740,True)
    for k,x in enumerate(('Menu opens','Text fits','Buy works')): 
        U=t-wt(l,'real')-.25*k
        if U>0: d.text((560,300+190*k),'✓',font=m(90),fill=GR,anchor='lm');d.text((640,300+190*k),x,font=i(52),fill=WH,anchor='lm')
    return im
def s_recap(t,l):
    im,d=base('Phone first');rows(im,d,t,l['t0'],(('F12','phone icon'),('375 px','nothing sideways'),('Buttons','thumb size'),('Prompt','phone first'),('Real phone','one hand')));return im
def draw(sh,t): return globals()[sh](t,LN[sh])
