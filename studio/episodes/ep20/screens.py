from kit import *
def head(d,U,y=150):
    if U>0: d.rounded_rectangle((44,y,956,y+150),28,fill=PN,outline=OR,width=6);d.text((84,y+75),'toast-super-fast',font=m(66),fill=WH,anchor='lm')
def s_look(t,l):
    im,d=base('Terminal');a=wt(l,'install')-.6;o=wt(l,'open')-.1
    if t<o:
        d.text((60,170),'$ npm install',font=m(84),fill=WH);d.text((60,280),'toast-super-fast',font=m(70),fill=GY)
        if t>a: box(d,t-a,470,720,'WAIT',i(170),WH,(200,36,58),WH)
        return im
    im,d=base('npmjs.com');head(d,t-o)
    if t>wt(l,'page')-.1:
        for k,(y,w) in enumerate(((390,700),(460,820),(530,560))): d.rounded_rectangle((60,y,60+w*e3((t-wt(l,'page')+.1-.08*k)/.3),y+34),16,fill=(62,58,84))
    box(d,t-wt(l,'npm')+.05,640,830,'Is this real?',i(92),(24,10,4),OR);return im
def sig(d,Y,k,v,U,bad):
    if U<=0: return
    s=int(40*(1-e3(U/.22)));Y+=s;d.rounded_rectangle((44,Y-85,956,Y+85),28,fill=RB if bad else PN,outline=(255,90,110) if bad else None,width=6);d.text((84,Y),k,font=i(66),fill=WH,anchor='lm');d.text((920,Y),v,font=i(74),fill=RD,anchor='rm')
def s_signs(t,l):
    im,d=base('npmjs.com')
    for k,(w,a,b) in enumerate((('downloads','Downloads','4'),('age','Age','1 day'),('code','Code link','none ✗'))): sig(d,250+215*k,a,b.replace(' ✗',''),t-wt(l,w)+.12,1)
    box(d,t-l['t1']+.05,800,930,'Walk away',i(80),WH,(190,34,56));return im
def s_rule(t,l):
    im,d=base('CLAUDE.md');a=wt(l,'never');b=wt(l,'without');d.text((70,175),'# Our rules',font=m(80),fill=OR,anchor='lm');d.rounded_rectangle((44,260,956,800),28,fill=PN);typ(d,(84,300),'- Never add a\n  package',t-a+.05,.8,m(84),WH,120,t<b-.1)
    if t>b-.1: typ(d,(84,545),'  without asking\n  me first',t-b+.1,.9,m(84),OR,120)
    box(d,t-l['t1']+.1,830,950,'✓ Saved',i(72),GR,GB,GO);return im
def s_known(t,l):
    im,d=base('Claude Code');a=wt(l,'can');b=wt(l,'already');d.rounded_rectangle((44,130,956,480),30,fill=PN,outline=OR,width=7);typ(d,(84,180),'Can we do this with\nwhat we already\nhave?',t-a+.05,1.5,m(70),WH,100)
    if t>b: box(d,t-b,540,690,'0 new packages',i(80),GR,GB,GO);box(d,t-b-.25,720,870,'12 lines of code',i(80),WH,PN)
    return im
def s_recap(t,l):
    im,d=base('Before you install');rows(im,d,t,l['t0'],(('Look it up','on npm'),('Downloads','age, code link'),('Rule','ask me first'),('Need it?','use what you have')),215,205,66);return im
def draw(sh,t): return globals()[sh](t,LN[sh])
