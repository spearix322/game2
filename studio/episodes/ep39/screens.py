from kit import *
def s_noindex(t,l):
    im,d=base('Search in all files');a=wt(l,'search');w=wt(l,'noindex');h=wt(l,'hides');d.rounded_rectangle((44,140,956,300),80,fill=PN,outline=OR,width=7);d.ellipse((92,184,146,238),outline=WH,width=10);d.line((140,232,166,260),fill=WH,width=11);typ(d,(200,172),'noindex',t-w+.1,.6,m(86),WH)
    row(d,440,'layout.tsx','1 found',t-w-.65,0,72,76,62);big(d,t-h,600,860,'HIDDEN',5,170);return im
def s_console(t,l):
    im,d=base('Google Search Console');a=wt(l,'open');b=wt(l,'add');big(d,t-a,170,350,'Search Console',2,100);big(d,t-wt(l,'free')+.05,390,500,'Free',1,72);say(d,585,'Add your site',t-b+.1,60)
    if t>b-.1: edit(d,630,790,'myapp.com',t-b,.5,100,OR)
    return im
def s_request(t,l):
    im,d=base('URL inspection');a=wt(l,'paste');p=wt(l,'press');edit(d,150,310,'https://myapp.com/',t-a+.05,.7,72);row(d,430,'Not on Google yet','',t-wt(l,'top'),2,66,66,60,False);k=8 if 0<t-p-.35<.15 else 0;big(d,t-p+.05,540+k,740+k,'Request indexing',3,92);big(d,t-l['t1']+.15,800,930,'✓ Requested',1,76);return im
def s_map(t,l):
    im,d=base('sitemap.xml');a=wt(l,'give');b=wt(l,"that's");big(d,t-a,130,290,'sitemap.xml',4,104,True)
    for k,x in enumerate(('myapp.com/','myapp.com/pricing','myapp.com/help','myapp.com/blog')): row(d,400+145*k,x,'✓',t-b-.14*k+.1,1,62,62,76)
    return im
def s_title(t,l):
    im,d=base('Google');a=wt(l,'say');h=wt(l,'home')
    def res(y,ti,s,U,c):
        if U<=0: return
        y+=int(40*(1-e3(U/.22)));d.rounded_rectangle((44,y,956,y+300),28,fill=(246,246,250));d.text((84,y+62),'myapp.com',font=i(46),fill=(90,90,110),anchor='lm');d.text((84,y+145),ti,font=i(66),fill=(26,60,200),anchor='lm');d.text((84,y+230),s,font=i(46),fill=(70,70,90),anchor='lm');d.rounded_rectangle((44,y,956,y+300),28,outline=c,width=10)
    res(140,'Split bills with friends','Free app. Ready in a minute.',t-a,GO);res(530,'Home','No description.',t-h+.05,(240,70,90));return im
def s_recap(t,l):
    im,d=base('Get found on Google');rows(im,d,t,l['t0'],(('noindex','remove it'),('Search Console','add your site'),('Your link','request indexing'),('Sitemap','all your pages'),('Title','what it does')));return im
def draw(sh,t): return globals()[sh](t,LN[sh])
