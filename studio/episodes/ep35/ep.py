# One 4,000 line file: split it
L=[
('q1','max','max',.08,"One file! Four thousand lines! And I didn't write a single one!"),
('q2','bot','bot',.1,"Everything is in there. Somewhere."),
('q3','max','two',.1,"Don't sneeze! Nobody sneeze!"),
('q4','bot','two',.12,"Every new idea went on the same pile. Now even I read it in pieces."),
('q5','bot','bot',.12,"So I fix the top, and I break the bottom."),
('r1','bot','s_find',.12,"First, ask me: what are my ten longest files?"),
('r2','bot','s_one',.12,"One file, one job. Login here. Cart there."),
('r3','bot','s_move',.12,"Then say: split it into small files. Move the code. Change nothing else."),
('r4','bot','s_test',.12,"One piece at a time. Move it, test it, commit it."),
('r4m','max','two',.12,"I can see my desk again!"),
('r5','bot','s_rule',.12,"And make it a rule: no file over three hundred lines."),
('y1','max','max',.08,"So now you can read it all?"),
('y2','bot','bot',.12,"Yes. Even your angry comments."),
('y3','bot','s_recap',1.7,"Save this, before your next feature! And tell me, how long is your longest file?"),
]
HOOK='4,000 LINES';PUNCH='four';KEY=1
TIPS=['r1','r2','r3','r4','r5'];MOOD=[('c3','r1'),('c4','r3'),('c2','r4m')]
EX=dict(q1=(-1,1,.2,0,'head'),q3=(-.8,1,0,0,'talk'),q4=(-.8,.9,0,0,'rest'),r4m=(1,.4,0,0,'cheer'),y1=(.7,.2,0,0,'talk'))
SIGN=dict(q5=('OOPS AGAIN','break'),y2=('// WHY?!','angry'))
YAW=dict(q3=.3,q4=.35,r4m=.3);SUS=dict(q2=.3,q5=.35,y2=.4);RIGHT=('q3','q4','r4m');HAPPY=('q2','r4m','y2','y3');TREM=('q1',)
ZOOM=[('r1','what',1.3,500,300),('r1','ten',1.35,500,560),('r2','one#1',1.3,500,330),('r2','cart',1.35,500,640),('r3','split',1.35,500,300),('r3','change',1.38,500,680),('r4','move',1.35,500,300),('r4','commit',1.35,500,700),('r5','make',1.3,500,300),('r5','three',1.38,500,640),('y3',.35,1.34,500,560)]
