# Refresh and everything is gone: page memory vs. a database
L=[
('q1','max','max',.08,"I refreshed the page! And everything is gone!"),
('q2','bot','bot',.1,"Forty tasks. Zero tasks. Magic!"),
('q3','max','two',.1,"That was my whole week!"),
('q4','bot','two',.12,"Your app kept it in the page's memory. And refresh wipes that clean."),
('q5','bot','bot',.12,"It looked saved. It never was."),
('r1','bot','s_test',.12,"So test it. Add one thing, then refresh. Gone? Then it isn't saved."),
('r2','bot','s_local',.12,"Small stuff, like dark mode? Local storage is fine."),
('r3','bot','s_db',.12,"Real stuff goes in a database. Like Supabase{soopa_base}."),
('r3m','max','two',.12,"A safe, for my tasks!"),
('r4','bot','s_prompt',.12,"Paste this: save every change to the database, and load it when the page opens."),
('r5','bot','s_phone',.12,"Then log in on your phone. Same list? Now it's saved."),
('y1','max','max',.08,"So I can refresh now?"),
('y2','bot','bot',.12,"Go on. Press it. I dare you."),
('y3','bot','s_recap',1.7,"Save this, before your next refresh! And tell me, what did you lose?"),
]
HOOK='ALL GONE';PUNCH='and';KEY=1
TIPS=['r1','r2','r3','r4','r5'];MOOD=[('c3','r1'),('c4','r3'),('c2','y1')]
EX=dict(q1=(-1,1,.2,0,'head'),q3=(-1,.8,0,0,'head'),q4=(-.8,.7,0,0,'rest'),r3m=(1,.5,0,0,'cheer'),y1=(.3,.3,.1,0,'talk'))
SIGN=dict(q5=('NOT SAVED','never'),y2=('PRESS IT','press'))
YAW=dict(q3=.3,q4=.4,r3m=.3);SUS=dict(q5=.3,y2=.4);RIGHT=('q3','q4','r3m');HAPPY=('q2','r3m','y2','y3');TREM=('q1',)
ZOOM=[('r1','add',1.35,500,330),('r1','refresh',1.35,500,560),('r1','gone',1.4,500,800),('r2','small',1.35,500,330),('r2','local',1.38,500,680),('r3','real',1.35,500,300),('r3','like',1.38,500,700),
 ('r4','save',1.35,500,300),('r4','load',1.38,500,600),('r5','same',1.35,500,640),('y3',.35,1.34,500,560)]
