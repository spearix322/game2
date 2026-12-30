# The lost cent: floats vs. integer cents
L=[
('q1','max','max',.08,"My app can't count! It lost a cent!"),
('q2','bot','bot',.1,"Point one plus point two is point three. And a tiny bit."),
('q3','max','two',.1,"Come back here!"),
('q4','bot','two',.12,"A computer can't store most decimals exactly. So every price is a tiny bit off. And it adds up."),
('q5','bot','bot',.12,"One cent here. A thousand orders there."),
('r1','bot','s_cents',.12,"So don't save dollars. Save cents. Whole numbers only."),
('r2','bot','s_show',.12,"Put the dot back at the very end. Only on the screen."),
('r3','bot','s_round',.12,"Tax gives you half a cent? Pick one rule for rounding. And use it everywhere."),
('r3m','max','two',.12,"My cent! You came back!"),
('r4','bot','s_stripe',.12,"Stripe wants cents, too. Twenty dollars is two thousand."),
('r5','bot','s_prompt',.12,"Paste this: find every price saved as a decimal, and move it to cents."),
('y1','max','max',.08,"So my app can count now?"),
('y2','bot','bot',.12,"Better than you. No offense."),
('y3','bot','s_recap',1.7,"Save this, before your first sale! And tell me, what's your weirdest number bug?"),
]
HOOK='0.1 + 0.2 = ?!';PUNCH='it';KEY=2
TIPS=['r1','r2','r3','r4','r5'];MOOD=[('c3','r1'),('c4','r4'),('c2','y1')]
EX=dict(q1=(-1,1,.2,0,'head'),q3=(-.8,.9,.3,0,'talk'),q4=(-.8,.7,0,0,'rest'),r3m=(1,.8,0,0,'cheer'),y1=(.7,.2,0,0,'talk'))
SIGN=dict(q5=('-$10.00','thousand'),y2=('2+2=4','better'))
YAW=dict(q3=.3,q4=.35,r3m=.3);SUS=dict(q2=.3,q5=.3,y2=.4);RIGHT=('q3','q4','r3m');HAPPY=('q2','r3m','y2','y3');TREM=('q1',)
ZOOM=[('r1',"don't",1.35,500,300),('r1','save#1',1.38,500,640),('r2','put',1.35,500,300),('r2','only',1.35,500,680),('r3','half',1.35,500,300),('r3','pick',1.35,500,600),('r4','cents',1.3,500,330),('r4','two',1.38,500,640),('r5','find',1.35,500,300),('r5','move',1.35,500,680),('y3',.35,1.34,500,560)]
