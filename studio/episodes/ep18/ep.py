# Permission prompts: 93 clicks on YES
L=[
('q1','max','max',.08,"I clicked yes, ninety three times today!"),
('q2','bot','bot',.1,"Can I read this file? Can I? Please?"),
('q3','max','two',.1,"Yes! Yes! Yes! Yes!"),
('q4','bot','bot',.08,"Can I delete the whole project?"),
('q5','max','two',.12,"Yes! Wait. No! No! No!"),
('q6','bot','two',.12,"See? You stopped reading. That's the scary part."),
('r1','bot','s_perm',.12,"Fix it. Type /permissions{slash_permissions}, and allow the safe stuff. Like your tests."),
('r2','bot','s_fewer',.12,"Or type /fewer-permission-prompts{slash_fewer_permission_prompts}. I'll find the safe commands you use most."),
('r3','bot','s_deny',.12,"Then block the scary stuff. Deny means no. Every time."),
('r3m','max','two',.1,"Ha! It can't press it!"),
('r4','bot','s_mode',.12,"Small edits? Press shift tab, and I stop asking for each one."),
('y1','max','max',.08,"So now, I can just relax?"),
('y2','bot','bot',.12,"Yes. But when I still ask, please read it!"),
('y3','bot','s_recap',1.7,"Save this, and save your finger! And tell me, how many times did you click yes today?"),
]
HOOK='93 CLICKS';PUNCH=1.2;KEY=2
TIPS=['r1','r2','r3','r4'];MOOD=[('c3','r1'),('c4','r3'),('c2','y1')]
EX=dict(q1=(-.9,.6,.5,.2,'head'),q3=(-.3,0,.5,.3,'press'),q5=(-1,1,0,0,'head'),q6=(-.6,.7,0,0,'rest'),r3m=(1,.4,0,0,'talk'),y1=(.8,.1,0,.3,'talk'))
SIGN=dict(q2=('CAN I?','can#1'),q4=('DELETE ALL?','delete'),y2=('READ IT','please'))
YAW=dict(q3=.35,q5=.35,q6=.3,r3m=.35);SUS=dict(q6=.4);RIGHT=('q3','q5','q6','r3m');HAPPY=('q2','y3');TREM=('q5',)
ZOOM=[('r1','/permissions',1.35,500,240),('r1','safe',1.4,500,560),('r2','/fewer-permission-prompts',1.35,500,240),('r2','safe',1.4,500,640),
 ('r3','block',1.35,500,330),('r3','deny',1.42,500,560),('r4','press',1.35,500,300),('r4','stop',1.4,500,700),('y3',.35,1.34,500,560)]
