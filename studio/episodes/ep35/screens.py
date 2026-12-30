from kit import *
def s_find(t,l):
    im,d=base('Claude Code');a=wt(l,'what');b=wt(l,'ten');edit(d,130,350,'> My ten longest\n  files?',t-a+.05,.9,70)
    for k,(x,n,c) in enumerate((('app.js','4,012',0),('styles.css','1,130',2),('api.js','870',2),('...','',2))): row(d,450+140*k,x,n,t-b-.12*k,c,64,60,62)
    return im
def s_one(t,l):
    im,d=base('One file, one job');a=wt(l,'one',1)
    for k,(x,n,w) in enumerate((('login.js','log in','login'),('cart.js','the cart','cart'),('pay.js','payments','there'))): row(d,260+240*k,x,n,t-wt(l,w)-(.25 if k==2 else 0)+.05,1,76,100,64)
    return im
def s_move(t,l):
    im,d=base('Claude Code');a=wt(l,'split');b=wt(l,'move');c=wt(l,'change');pan(d,130,800);typ(d,(88,170),'Split app.js into\nsmall files.',t-a+.05,1.1,m(74),WH,105,t<b-.1)
    if t>b-.1: typ(d,(88,410),'Move the code.',t-b+.1,.6,m(74),WH,105,t<c-.1)
    if t>c-.1: typ(d,(88,560),'Change nothing\nelse.',t-c+.1,.8,m(82),OR,110)
    return im
def s_test(t,l):
    im,d=base('Piece by piece')
    for k,(x,w) in enumerate((('1. Move','move'),('2. Test','test'),('3. Commit','commit'))): row(d,250+190*k,x,'✓',t-wt(l,w)+.05,1,82,82,90,False)
    big(d,t-l['t1']+.1,760,910,'Then the next piece',2,72);return im
def s_rule(t,l):
    im,d=base('CLAUDE.md');a=wt(l,'make');b=wt(l,'no');say(d,190,'# Our rules',t-a,76,OR,True);edit(d,260,520,'- No file over\n  300 lines',t-b+.05,1.0,82);n=int(4012-3712*e3((t-wt(l,'three'))/.7));big(d,t-wt(l,'three')+.05,600,870,f'{n:,}',1 if n<=300 else 0,200);return im
def s_recap(t,l):
    im,d=base('No more giant files');rows(im,d,t,l['t0'],(('Find','ten longest files'),('Split','one file, one job'),('Move','change nothing else'),('Test','then commit'),('Rule','max 300 lines')));return im
def draw(sh,t): return globals()[sh](t,LN[sh])
