# A surprise AI bill: no limits on a public AI feature
L=[
('q1','max','max',.08,"Nine hundred dollars?! I was asleep!"),
('q2','bot','bot',.1,"You were. Your app wasn't."),
('q3','max','two',.1,"But I only have one user!"),
('q4','bot','two',.12,"And that user asked your AI{A.I.} forty thousand questions. In one night."),
('q5','bot','bot',.12,"Every answer costs you money. And nothing said stop."),
('r1','bot','s_cap',.12,"First, open your AI{A.I.} provider's billing page, and set a monthly spend limit."),
('r2','bot','s_rate',.12,"Then limit every user. Like twenty messages a day."),
('r3','bot','s_login',.1,"No login? No AI{A.I.}."),
('r3m','max','two',.12,"Bye bye, duck!"),
('r4','bot','s_prompt',.12,"Paste this: add a daily limit per user, and check it on the server."),
('r5','bot','s_short',.12,"And cap the answer length. Long answers cost more."),
('y1','max','max',.08,"So tonight, I can sleep?"),
('y2','bot','bot',.12,"Yes. And so can your wallet."),
('y3','bot','s_recap',1.7,"Save this, before you launch! And tell me, what was your worst surprise bill?"),
]
HOOK='BILL: $900';PUNCH=1.45;KEY=-2
TIPS=['r1','r2','r3','r4','r5'];MOOD=[('c3','r1'),('c4','r4'),('c7','y1')]
EX=dict(q1=(-1,1,.2,0,'head'),q3=(-.6,.8,0,0,'talk'),q4=(-1,1,0,0,'rest'),r3m=(1,.3,0,0,'wave'),y1=(.7,.1,0,.4,'talk'))
SIGN=dict(q5=('NO LIMIT','nothing'),y2=('GOOD NIGHT','so'))
YAW=dict(q4=.35,q3=.3);SUS=dict(q2=.6,q4=.4);RIGHT=('q3','q4','r3m');HAPPY=('y2','y3');TREM=('q1',)
ZOOM=[('r1','billing',1.35,500,300),('r1','monthly',1.4,500,620),('r2','limit',1.35,500,400),('r2','twenty',1.42,500,600),('r3',.05,1.3,500,500),
 ('r4','add',1.35,500,330),('r4','check',1.4,500,640),('r5','cap',1.35,500,300),('r5','long',1.38,500,640),('y3',.35,1.34,500,560)]
