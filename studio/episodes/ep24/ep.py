# Asked for a blue button, it changed 41 files: scope, plan mode, /diff
L=[
('q1','max','max',.08,"I asked for a blue button! It changed forty one files!"),
('q2','bot','bot',.1,"The button is blue! And I improved your login!"),
('q3','max','two',.1,"Who asked for all this?!"),
('q4','bot','two',.12,"You said: make it nicer. So I made everything nicer. Even the parts that worked."),
('q5','bot','bot',.12,"Small wish. Big mess."),
('r1','bot','s_scope',.12,"So say where. Only change the button, in this one file."),
('r2','bot','s_plan',.12,"Bigger job? Use plan mode. I show you the plan, before I start."),
('r3','bot','s_diff',.12,"Then type /diff{slash_diff}, and look at what changed."),
('r4','bot','s_undo',.12,"Too much? Say: undo everything, except the button."),
('r4m','max','two',.12,"One file! Just one!"),
('r5','bot','s_commit',.12,"Looks right? Commit it. Then ask for the next thing."),
('y1','max','max',.08,"And my old login?"),
('y2','bot','bot',.12,"It's back. I liked mine more."),
('y3','bot','s_recap',1.7,"Save this, for your next small change! And tell me, what did your AI{A.I.} improve, without asking?"),
]
HOOK='41 FILES?!';PUNCH='it';KEY=-1
TIPS=['r1','r2','r3','r4','r5'];MOOD=[('c3','r1'),('c4','r3'),('c2','r4m')]
EX=dict(q1=(-1,1,.3,0,'head'),q3=(-.9,.9,.4,0,'head'),q4=(-.8,.8,0,0,'rest'),r4m=(1,.5,0,0,'cheer'),y1=(-.2,.5,0,0,'talk'))
SIGN=dict(q5=('OOPS','big'),y2=('MINE: 10/10','liked'))
YAW=dict(q3=.3,q4=.35,r4m=.3);SUS=dict(q5=.35,y2=.4);RIGHT=('q3','q4','r4m');HAPPY=('q2','r4m','y2','y3');TREM=('q1','q3')
ZOOM=[('r1','only',1.35,500,330),('r1','one',1.38,500,700),('r2','use',1.35,500,260),('r2','plan#1',1.35,500,560),('r3','/diff',1.35,500,240),('r3','look',1.35,500,640),('r4','undo',1.35,500,300),('r4','except',1.38,500,680),('r5','commit',1.35,500,300),('r5','then',1.35,500,700),('y3',.35,1.34,500,560)]
