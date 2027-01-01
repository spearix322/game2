# 15-second beat-cut Short from a six-shot storyboard: bug, error, Claude, one command, success, save. 120 BPM, cuts on the beat
L=[
('q1','max','max',.1,"Ugh! This bug, again! And again!"),
('q2','max','two',.1,"Where is this error?!"),
('q3','bot','two',.1,"Hi! Let me help."),
('r1','bot','two',.1,"One command. Done!"),
('y1','max','two',.1,"It works! Was that magic?!"),
('y3','max','max',.1,"Save this, so you don't lose it!"),
]
AT=dict(q2=3,q3=5,r1=7,y1=9,y3=12);END=15   # line starts and total length, seconds
HOOK='BUG FOUND ×';PUNCH='bug';KEY=0;BEAT=.5;SNAP=True
TIPS=[];MOOD=[('c6','q3'),('c7','r1'),('c2','y1')]
BADGE=[('q2',.5,'y','99+ ERRORS','red'),('q3',.5,'y','CLAUDE CODE','orange'),('r1',.0,'t','/fix-everything','dark'),('y1',.5,'y','SUCCESS ✓','green')]
EX=dict(q1=(-1,.5,.7,0,'head'),q2=(-.8,.5,.7,0,'point'),q3=(.3,.9,0,0,'rest'),r1=(.5,.2,0,0,'rest'),y1=(1,.8,0,0,'cheer'),y3=(1,.3,0,0,'rest'))
SIGN={};YAW=dict(q3=.12,y1=.1,y3=.2);SUS={};RIGHT=('q2','r1');HAPPY=('q3','r1','y1','y3');TREM=('q1',)
ZOOM=[];CUTS=[(1.5,1.12,.5,.42),(4,1.1,.6,.62),(6,1.1,.4,.6),(8,1.1,.5,.55),(10.5,1.1,.5,.6),(13.5,1.08,.5,.45)]
