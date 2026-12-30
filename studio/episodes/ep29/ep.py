# Two Claudes in one folder: worktrees
L=[
('q1','max','max',.08,"I started two Claudes! Now they're fighting!"),
('q2','bot','bot',.1,"I fixed it! No, I fixed it! No, me!"),
('q3','max','two',.1,"Stop! That's one file!"),
('q4','bot','two',.12,"They worked in the same folder. One saved. Then the other one saved over it."),
('q5','bot','bot',.12,"Twice the speed. Half the code."),
('r1','bot','s_tree',.12,"Give each one its own folder. Git calls it a worktree."),
('r2','bot','s_cmd',.12,"Type claude --worktree{dash_dash_worktree}, and a name."),
('r3','bot','s_split',.12,"Then split the job. One does login. One does payments."),
('r3m','max','two',.12,"They're friends again!"),
('r4','bot','s_env',.12,"New folder? Your secret keys aren't in it. So tell Git which files to copy."),
('r5','bot','s_merge',.12,"Both done? Merge one, and test it. Then merge the other."),
('y1','max','max',.08,"So I can start ten?"),
('y2','bot','bot',.12,"You can. But somebody has to check it all. You."),
('y3','bot','s_recap',1.7,"Save this, for your next two jobs! And tell me, how many do you run at once?"),
]
HOOK='CLAUDE VS CLAUDE';PUNCH='now';KEY=1
TIPS=['r1','r2','r3','r4','r5'];MOOD=[('c3','r1'),('c4','r3'),('c2','y1')]
EX=dict(q1=(-1,1,.1,0,'head'),q3=(-.9,.9,.4,0,'head'),q4=(-.6,.7,0,0,'rest'),r3m=(1,.4,0,0,'cheer'),y1=(1,.6,0,0,'talk'))
SIGN=dict(q5=('OOPS','half'),y2=('GOOD LUCK','you#1'))
YAW=dict(q3=.3,q4=.35,r3m=.3);SUS=dict(q5=.35,y2=.45);RIGHT=('q3','q4','r3m');HAPPY=('q2','r3m','y3');TREM=('q1','q3')
ZOOM=[('r1','give',1.3,500,330),('r1','worktree',1.4,500,760),('r2','type',1.35,500,300),('r2','name',1.35,500,640),('r3','login',1.35,500,330),('r3','payments',1.35,500,600),('r4','new',1.35,500,280),('r4','tell',1.38,500,660),('r5','merge',1.35,500,300),('r5','then',1.38,500,640),('y3',.35,1.34,500,560)]
