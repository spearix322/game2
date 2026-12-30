from kit import *
def pic(d,x0,y0,x1,y1):
    w=x1-x0;h=y1-y0;d.rounded_rectangle((x0,y0,x1,y1),22,fill=(89,182,255));d.ellipse((x1-w*.26,y0+h*.12,x1-w*.26+h*.26,y0+h*.38),fill=(255,220,110));d.rectangle((x0+6,y1-h*.24,x1-6,y1-14),fill=(63,154,85));cx=x0+w*.38;cy=y0+h*.56;s=h*.23;d.rounded_rectangle((cx-s,cy-s,cx+s,cy+s),int(s*.3),fill=(232,98,44))
    for q in(-1,1): d.rounded_rectangle((cx+q*s*.4-s*.12,cy-s*.35,cx+q*s*.4+s*.12,cy+s*.2),6,fill=(10,8,20))
def s_tags(t,l):
    im,d=base('page.html');a=wt(l,'add');b=wt(l,'open');pan(d,130,570)
    for k,(x,v) in enumerate((('og:title','My App'),('og:description','Try it today'),('og:image','https://...'),('og:url','https://...'))):
        if t>a+.2*k: d.text((84,195+103*k),x,font=m(56),fill=OR,anchor='lm');d.text((918,195+103*k),v,font=m(46),fill=WH,anchor='rm')
    big(d,t-b+.02,660,870,'Open Graph',4,130);return im
def s_img(t,l):
    im,d=base('Link preview');a=l['t0'];p=wt(l,'picture');d.rounded_rectangle((44,130,956,870),34,fill=(246,246,250))
    if t>p-.05: pic(d,74,160,926,610)
    else: d.rounded_rectangle((74,160,926,610),22,fill=(150,152,164))
    if t>wt(l,'title')-.05: d.text((84,690),'My App',font=i(84),fill=(24,22,36),anchor='lm')
    if t>wt(l,'description')-.05: d.text((84,795),'Try it today',font=i(60),fill=(110,108,130),anchor='lm')
    say(d,930,'1200 x 630',t-p-.2,56,OR,True,'mm');return im
def s_full(t,l):
    im,d=base('og:image');a=wt(l,'full');b=wt(l,'not');say(d,195,'Full address',t-a+.05,64);big(d,t-a,250,480,'https://myapp.com\n/cover.png',1,76,True);say(d,590,'Only half',t-b+.05,64);big(d,t-b,640,820,'/cover.png',0,84,True);return im
def s_prompt(t,l):
    im,d=base('Claude Code');a=wt(l,'add');c=wt(l,'each');pan(d,130,790);typ(d,(88,170),'Add Open Graph\ntags to every page.',t-a+.05,1.5,m(72),WH,110,t<c-.1)
    if t>c-.1: typ(d,(88,490),'Each with its\nown title.',t-c+.1,.9,m(80),OR,115)
    big(d,t-l['t1']+.2,830,950,'✓ Done. Share it!',1,68);return im
def s_cache(t,l):
    im,d=base('Sharing Debugger');s=wt(l,'saved');f=wt(l,"facebook's");n=t>wt(l,'load')+.1;row(d,240,'Preview','new ✓' if n else 'old, saved',t-s,1 if n else 0,78,84,64,False);big(d,t-f+.05,400,570,'Scrape Again',3,100)
    if t>f+.3:
        if n: pic(d,250,630,750,920)
        else: d.rounded_rectangle((250,630,750,920),22,fill=(150,152,164));d.text((500,775),'?',font=i(150),fill=WH,anchor='mm')
    return im
def s_recap(t,l):
    im,d=base('A link people click');rows(im,d,t,l['t0'],(('Open Graph','a few lines'),('Picture','1200 x 630'),('Address','full, with https'),('Prompt','every page'),('Still gray?','Sharing Debugger')));return im
def draw(sh,t): return globals()[sh](t,LN[sh])
