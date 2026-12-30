from kit import *
def s_test(t,l):
    im,d=base('Your app');a=wt(l,'add');r=wt(l,'refresh');g=wt(l,'gone')
    if t<r+.35: row(d,330,'Buy milk','new',t-a,2,80,90,60,False)
    box(d,t-r+.05,480,640,'Refresh',i(96),WH,(47,107,255));big(d,t-g,710,890,'✗ NOT SAVED',5,96);return im
def s_local(t,l):
    im,d=base('localStorage');a=wt(l,'small')
    for k,(x,r) in enumerate((('Dark mode','ok'),('Language','ok'))): row(d,240+165*k,x,'✓',t-a-.3*k,1,72,70,80,False)
    big(d,t-wt(l,'local')+.05,560,780,'localStorage',4,96,True);say(d,860,'only on this browser',t-wt(l,'fine'),58,GY,al='mm');return im
def s_db(t,l):
    im,d=base('Database: tasks');a=wt(l,'real')
    for k,x in enumerate(('Buy milk','Call Anna','Fix login')): row(d,210+150*k,x,'saved ✓',t-a-.18*k,1,66,64,52,False)
    big(d,t-wt(l,'like')+.02,680,890,'Supabase',1,120);return im
def s_prompt(t,l):
    im,d=base('Claude Code');a=wt(l,'save');c=wt(l,'load');pan(d,130,790);typ(d,(88,170),'Save every change\nto the database.',t-a+.05,1.1,m(76),WH,110,t<c-.1)
    if t>c-.1: typ(d,(88,470),'Load it when the\npage opens.',t-c+.1,1.0,m(76),OR,110)
    big(d,t-l['t1']+.3,830,950,'✓ Done. Refresh!',1,66);return im
def s_phone(t,l):
    im,d=base('Two screens, one list');a=wt(l,'log');s=wt(l,'same')
    d.rounded_rectangle((60,200,560,560),26,fill=PN,outline=GY,width=8);d.rectangle((40,560,580,590),fill=GY);u=e3((t-a)/.3);X=int(660+400*(1-u));d.rounded_rectangle((X,170,X+280,680),44,fill=PN,outline=WH,width=9)
    for k in range(3):
        y=260+95*k;d.rounded_rectangle((100,y,520,y+62),16,fill=GB,outline=GO,width=4)
        if t>s-.25+.12*k: d.rounded_rectangle((X+30,y+20,X+250,y+82),16,fill=GB,outline=GO,width=4)
    big(d,t-wt(l,'now'),740,910,'✓ SAVED',1,110);return im
def s_recap(t,l):
    im,d=base('Survive the refresh');rows(im,d,t,l['t0'],(('Test','add, then refresh'),('localStorage','small stuff'),('Database','real stuff'),('Prompt','save and load'),('Phone','same list?')));return im
def draw(sh,t): return globals()[sh](t,LN[sh])
