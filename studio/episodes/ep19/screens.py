from kit import *
import math
def s_cap(t,l):
    im,d=base('Billing');o=l['t0']+.15;m_=wt(l,'monthly')-.1
    if t>o:
        u=e3((t-o)/.6);d.text((60,190),'This month',font=i(62),fill=GY,anchor='lm');d.text((940,190),f'${int(900*u)}',font=i(96),fill=RD,anchor='rm');d.rounded_rectangle((44,265,956,335),34,fill=(50,46,70));d.rounded_rectangle((44,265,44+max(70,912*u),335),34,fill=(240,70,90))
    if t>m_:
        d.rounded_rectangle((44,420,956,660),30,fill=PN,outline=OR,width=7);d.text((84,485),'Monthly spend limit',font=i(56),fill=GY,anchor='lm');typ(d,(84,540),'$20',t-m_-.1,.35,m(96),WH)
    box(d,t-wt(l,'limit')-.05,720,880,'✓ Limit set',i(84),GR,GB,GO);return im
def s_rate(t,l):
    im,d=base('Your app');a=wt(l,'limit');w=wt(l,'twenty');n=int(min(20,max(0,(t-a)/.055)))
    for k in range(20):
        x=100+(k%5)*165;y=170+(k//5)*115;d.rounded_rectangle((x,y,x+140,y+92),24,fill=(OR if k<n else PN));d.ellipse((x+34,y+40,x+46,y+52),fill=(24,10,4) if k<n else GY);d.ellipse((x+64,y+40,x+76,y+52),fill=(24,10,4) if k<n else GY);d.ellipse((x+94,y+40,x+106,y+52),fill=(24,10,4) if k<n else GY)
    if t>w: box(d,t-w,670,800,f'{n} / 20 today',i(74),WH,PN)
    if n>=20: box(d,t-max(w+.25,a+1.1),820,950,'Come back tomorrow',i(68),RD,RB,(255,90,110))
    return im
def s_login(t,l):
    im,d=base('Your app');a=l['t0'];z=int(6*abs(math.sin((t-a)*20))*max(0,1-(t-a-.7)*2)) if t>a+.7 else 0
    d.rounded_rectangle((270,360,730,700),50,fill=(255,184,46));d.arc((350,170,650,560),180,360,fill=(210,216,226),width=52);d.ellipse((450,450,550,550),fill=(40,24,10));d.rectangle((482,520,518,625),fill=(40,24,10));box(d,t-a-.35,770,920,'Log in first',i(88),WH,(47,107,255));return im
def s_prompt(t,l):
    im,d=base('Claude Code');a=wt(l,'add');c=wt(l,'check');d.rounded_rectangle((44,130,956,800),30,fill=PN,outline=OR,width=7);typ(d,(90,180),'Add a daily\nlimit per user.',t-a+.05,1.0,m(88),WH,125,t<c-.1)
    if t>c-.1: typ(d,(90,470),'Check it on\nthe server.',t-c+.1,.9,m(88),OR,125)
    box(d,t-l['t1']+.25,830,950,'✓ Done. Test it!',i(66),GR,GB,GO);return im
def s_short(t,l):
    im,d=base('ai.ts');c=wt(l,'cap');g=wt(l,'long');d.rounded_rectangle((44,130,956,330),28,fill=PN,outline=OR,width=7);typ(d,(84,185),'max_tokens: 500',t-c+.05,.7,m(88),WH)
    for k,(x,y,v,cl) in enumerate((('Long answer',430,.95,(240,70,90)),('Short answer',670,.22,GO))):
        U=t-g+.05-.25*k
        if U>0: d.text((60,y),x,font=i(66),fill=WH,anchor='lm');d.rounded_rectangle((44,y+55,44+max(60,912*v*e3(U/.5)),y+145),30,fill=cl);d.text((74,y+100),'$$$$$$' if k==0 else '$',font=i(66),fill=WH if k==0 else (10,40,24),anchor='lm')
    return im
def s_recap(t,l):
    im,d=base('No surprise bills');rows(im,d,t,l['t0'],(('Spend limit','at your provider'),('Daily limit','per user'),('Login','before AI'),('Server','checks the limit'),('max_tokens','shorter answers')));return im
def draw(sh,t): return globals()[sh](t,LN[sh])
