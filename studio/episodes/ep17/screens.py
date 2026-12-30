from kit import *
def s_stop(t,l):
    im,d=base('Claude Code');a=wt(l,'/rewind');s=wt(l,'stop');g=wt(l,'go')
    if t<a-.15:
        for k in range(2): box(d,t-l['t0']-.25*k,190+170*k,340+170*k,f'Fix {k+1}  ✗',m(84),RD,RB,(255,90,110))
        if t>s-.05: box(d,t-s+.05,590,830,'STOP',i(170),WH,(200,36,58),WH)
        return im
    cmd(d,'/rewind',t-a+.05)
    for k,(x,c) in enumerate((('It works','ok'),('Fix 1',0),('Fix 2',0),('Fix 3',0))):
        U=t-a-.55-.08*k
        if U<=0: continue
        Y=350+145*k;on=k==0 and t>g-.05;gone=k and t>g+.1*(4-k)
        d.rounded_rectangle((44,Y,956,Y+125),24,fill=GB if on else (28,26,38) if gone else PN if k==0 else RB,outline=GO if on else None,width=8);d.text((90,Y+62),('› ' if on else '  ')+x,font=m(72),fill=GR if on else (96,92,116) if gone else WH if k==0 else RD,anchor='lm')
        if gone: d.line((170,Y+62,430,Y+62),fill=(96,92,116),width=8)
    return im
def s_error(t,l):
    im,d=base('Claude Code');a=wt(l,'paste');b=wt(l,'not')
    E=('TypeError: price is','undefined','  at total (cart.ts:42)','  at Checkout (page.tsx)')
    U=t-a
    if U>0:
        n=int(min(4,1+U/.22));d.rounded_rectangle((44,150,956,610),28,fill=RB,outline=(255,90,110),width=7)
        for k in range(n): d.text((80,225+100*k),E[k],font=m(56),fill=RD if k<2 else (225,170,180),anchor='lm')
    if t>b-.1:
        box(d,t-b+.1,690,900,'"it\'s broken"',i(88),GY,PN)
        if t>wt(l,'broken')-.1: v=e3((t-wt(l,'broken')+.1)/.2);d.line((130,795,130+740*v,795),fill=(255,80,100),width=16)
    return im
def s_cause(t,l):
    im,d=base('Claude Code');a=wt(l,'find');b=wt(l,"don't");c=wt(l,'code')
    d.rounded_rectangle((44,130,956,740),30,fill=PN,outline=OR,width=7);typ(d,(90,185),'Find the cause\nfirst.',t-a+.05,.8,m(90),WH,125,t<b-.1)
    if t>b-.1: typ(d,(90,470),"Don't change\nany code yet.",t-b+.1,.9,m(90),OR,125)
    if t>c+.1: box(d,t-c-.1,780,940,'cart.ts:42 found it',m(68),GR,GB,GO)
    return im
def s_test(t,l):
    im,d=base('Terminal');a=wt(l,'write');f=wt(l,'fails');x=wt(l,'then');g=wt(l,'green');d.text((70,150),'$',font=m(80),fill=OR);typ(d,(140,150),'npm test',t-a+.05,.6,m(80),WH)
    if t>f-.1: ok=t>g-.1;box(d,t-(g-.1 if ok else f-.1),300,520,'✓ PASS' if ok else '✗ FAIL',m(130),GR if ok else RD,GB if ok else RB,GO if ok else (255,90,110))
    if t>x: d.rounded_rectangle((44,590,956,900),28,fill=PN);d.text((90,665),'cart.ts:42',font=m(60),fill=GY,anchor='lm');d.text((90,755),'- item.cost',font=m(70),fill=RD,anchor='lm')
    if t>x+.35: d.text((90,840),'+ item.price',font=m(70),fill=GR,anchor='lm')
    return im
def s_recap(t,l):
    im,d=base('Stop the fix loop');rows(im,d,t,l['t0'],(('/rewind','after 2 bad fixes'),('Whole error','not "broken"'),('Cause first','no code yet'),('Failing test','then the fix')),215,205,66);return im
def draw(sh,t): return globals()[sh](t,LN[sh])
