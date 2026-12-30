from kit import *
def row(d,Y,x,ok,U,h=62,f=60):
    if U<=0: return
    s=int(40*(1-e3(U/.22)));Y+=s;d.rounded_rectangle((44,Y-h,956,Y+h),24,fill=GB if ok else RB,outline=GO if ok else (255,90,110),width=6);d.text((84,Y),x,font=m(f),fill=GR if ok else RD,anchor='lm');d.text((905,Y),'✓' if ok else '✗',font=m(74),fill=GR if ok else RD,anchor='mm')
def s_perm(t,l):
    im,d=base('Claude Code');a=wt(l,'/permissions');s=wt(l,'allow');z=wt(l,'like');cmd(d,'/permissions',t-a+.05,.7)
    if t>s-.1: d.text((60,365),'Allow',font=i(70),fill=GR,anchor='lm')
    row(d,480,'Bash(npm test *)',1,t-z+.05);row(d,630,'Bash(npm run lint)',1,t-z-.2);row(d,780,'Bash(git status)',1,t-z-.4)
    return im
def s_fewer(t,l):
    im,d=base('Claude Code');a=wt(l,'/fewer-permission-prompts');f=wt(l,"i'll");d.rounded_rectangle((44,130,956,350),28,fill=PN,outline=OR,width=6);typ(d,(84,150),'> /fewer-permission\n  -prompts',t-a+.05,1.1,m(68),WH,95)
    for k,(x,n) in enumerate((('git status','31 clicks'),('git diff','24 clicks'),('ls','19 clicks'))):
        U=t-f-.18*k
        if U>0: Y=470+165*k;g=t>wt(l,'safe')+.15*k;row(d,Y,x,1,U) if g else (d.rounded_rectangle((44,Y-62,956,Y+62),24,fill=PN),d.text((84,Y),x,font=m(60),fill=WH,anchor='lm'),d.text((920,Y),n,font=i(50),fill=GY,anchor='rm'))
    return im
def s_deny(t,l):
    im,d=base('Claude Code');b=wt(l,'block');n=wt(l,'deny')
    if t>b-.1: d.text((60,175),'Deny',font=i(84),fill=RD,anchor='lm')
    row(d,310,'Bash(rm *)',0,t-b);row(d,460,'Bash(git push *)',0,t-b-.25);row(d,610,'Read(./.env)',0,t-b-.5);box(d,t-n,730,920,'NO. EVERY TIME.',i(90),WH,(190,34,56));return im
def s_mode(t,l):
    im,d=base('Claude Code');p=wt(l,'press');q=wt(l,'stop')-.1
    for x,X0,X1 in(('Shift',90,500),('Tab',560,910)):
        k=14 if 0<t-p-.45<.22 else 0;d.rounded_rectangle((X0,190,X1,400),34,fill=(30,28,44));d.rounded_rectangle((X0,170+k,X1,370+k),34,fill=(66,62,92),outline=OR if k else (120,116,150),width=8);d.text(((X0+X1)//2,268+k),x,font=i(96),fill=WH,anchor='mm')
    box(d,t-p-.6,470,620,'accept edits on',m(78),GR,GB,GO)
    for k,x in enumerate(('menu.tsx','cart.tsx')): box(d,t-q-.2*k,660+140*k,785+140*k,x+' edited ✓',m(62),WH,PN)
    return im
def s_recap(t,l):
    im,d=base('Fewer clicks, same safety');rows(im,d,t,l['t0'],(('/permissions','allow safe'),('/fewer-...-prompts','find them'),('Deny','block scary'),('Shift + Tab','small edits')),215,205,62);return im
def draw(sh,t): return globals()[sh](t,LN[sh])
