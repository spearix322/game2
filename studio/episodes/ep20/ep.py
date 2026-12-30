# AI-invented packages (slopsquatting)
L=[
('q1','max','max',.08,"My AI{A.I.} installed a package it made up!"),
('q2','bot','bot',.1,"It sounded so real!"),
('q3','max','two',.1,"If it's fake, who sent this box?"),
('q4','bot','two',.12,"Someone saw the fake name, and published it first. With bad code inside."),
('q5','bot','bot',.12,"One study tested sixteen AI{A.I.} models. One in five package names didn't exist."),
('r1','bot','s_look',.12,"So look before you install. Open the package page on npm{N_P_M}."),
('r2','bot','s_signs',.1,"Check the downloads, the age, and the code link."),
('r2m','max','max',.12,"Four downloads? Born yesterday?!"),
('r3','bot','s_rule',.12,"Then give me a rule. Never add a package, without asking me first."),
('r4','bot','s_known',.12,"And ask: can we do this, with what we already have?"),
('r4m','max','two',.12,"Return to sender!"),
('y1','max','max',.08,"So I can't trust you?"),
('y2','bot','bot',.12,"Trust me. But always check the box."),
('y3','bot','s_recap',1.7,"Save this, before your next install! And tell me, did your AI{A.I.} ever make one up?"),
]
HOOK='FAKE PACKAGE';PUNCH=1.35;KEY=1
TIPS=['r1','r2','r3','r4'];MOOD=[('c3','r1'),('c4','r3'),('c2','r4m')]
EX=dict(q1=(-1,1,.2,0,'head'),q3=(-.6,.8,0,0,'talk'),q4=(-1,1,0,0,'rest'),r2m=(-.5,.9,.3,0,'talk'),r4m=(1,.4,0,0,'cheer'),y1=(-.2,.3,.3,0,'talk'))
SIGN=dict(q5=('1 IN 5','one#1'),y2=('CHECK IT','check'))
YAW=dict(q3=.3,q4=.4);SUS=dict(q2=.3,q4=.5);RIGHT=('q3','q4','r4m');HAPPY=('y2','y3');TREM=('q4',)
ZOOM=[('r1','open',1.35,500,260),('r1','npm',1.38,500,560),('r2',.02,1.35,500,300),('r2','age',1.38,500,520),('r2','code',1.38,500,760),
 ('r3','never',1.38,500,420),('r3','without',1.38,500,560),('r4','can',1.35,500,300),('r4','already',1.38,500,700),('y3',.35,1.34,500,560)]
