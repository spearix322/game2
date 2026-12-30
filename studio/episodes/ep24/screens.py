from kit import *
def s_scope(t,l):
    im,d=base('Claude Code');a=wt(l,'only');b=wt(l,'this');big(d,t-l['t0']-.05,130,250,'"make it nicer"',0,64);edit(d,290,590,'Only change the\nbutton color in\nHeader.tsx',t-a+.05,1.2,72);big(d,t-b,680,880,'1 file',1,130);return im
def s_plan(t,l):
    im,d=base('Claude Code');a=wt(l,'use');p=wt(l,'plan',1);box(d,t-a+.05,130,290,'plan mode on',m(88),(24,10,4),OR)
    for k,x in enumerate(('1. Header.tsx','2. button.css','3. Run the tests')): row(d,410+140*k,x,'',t-p-.18*k,2,66,60)
    big(d,t-wt(l,'before')+.05,800,930,'No changes yet',1,72);return im
def s_diff(t,l):
    im,d=base('Claude Code');cmd(d,'/diff',t-wt(l,'/diff')+.05,.4);a=wt(l,'look')
    for k,(x,r,c) in enumerate((('Header.tsx','+1 -1',1),('login.tsx','+212 -180',0),('cart.tsx','+97 -64',0),('+ 38 more','why?!',0))): row(d,400+145*k,x,r,t-a+.05-.16*k,c,62,62,54)
    return im
def s_undo(t,l):
    im,d=base('Claude Code');a=wt(l,'undo');edit(d,140,420,'Undo everything,\nexcept the button.',t-a+.05,1.3,74);b=wt(l,'except');n=int(max(1,41-40*e3((t-b)/.8)));big(d,t-b,500,820,f'{n} file'+('s' if n>1 else ''),1 if n<2 else 0,170);return im
def s_commit(t,l):
    im,d=base('Terminal');c=wt(l,'commit');h=wt(l,'then');edit(d,140,430,'git commit -am\n"blue button"',t-c+.05,.9,78);big(d,t-h+.15,500,640,'✓ Saved',1,86);big(d,t-wt(l,'next')+.05,720,900,'Next wish?',4,110);return im
def s_recap(t,l):
    im,d=base('Small change, small diff');rows(im,d,t,l['t0'],(('Say where','one file'),('Plan mode','plan first'),('/diff','see the changes'),('Too much?','undo the rest'),('Commit','then the next')));return im
def draw(sh,t): return globals()[sh](t,LN[sh])
