# One number in the URL shows a stranger's order (missing owner check)
L=[
('q1','max','max',.08,"He changed one number! And saw a stranger's order!"),
('q2','bot','bot',.1,"Order seven. Order eight. Order nine. Fun!"),
('q3','max','two',.1,"That's not his locker!"),
('q4','bot','two',.12,"Your app checked that he's logged in. But never checked, if the order is his."),
('q5','bot','bot',.12,"Logged in doesn't mean allowed."),
('r1','bot','s_try',.12,"Try it yourself. Make two accounts. Open one's order from the other."),
('r2','bot','s_check',.12,"The fix is on your server. Ask: does this order belong to this user?"),
('r3','bot','s_404',.12,"No? Then answer: not found. And say nothing more."),
('r3m','max','two',.12,"Locked! Finally!"),
('r4','bot','s_ids',.12,"Long random IDs{eye_deez} help. But they're not a lock."),
('r5','bot','s_prompt',.12,"Paste this: check the owner, on every route that takes an ID{eye_dee}."),
('y1','max','max',.08,"Did he see only one order?"),
('y2','bot','bot',.12,"Let's check the logs. Sit down first."),
('y3','bot','s_recap',1.7,"Save this, before you launch! And tell me, did you ever change a number in a link?"),
]
HOOK='NOT HIS ORDER';PUNCH='and';KEY=0
TIPS=['r1','r2','r3','r4','r5'];MOOD=[('c3','r1'),('c4','r3'),('c7','y1')]
EX=dict(q1=(-1,1,.2,0,'head'),q3=(-.8,.9,.3,0,'talk'),q4=(-.8,.8,0,0,'rest'),r3m=(1,.2,0,0,'cheer'),y1=(-.6,.7,0,0,'talk'))
SIGN=dict(q5=('WHOSE IS IT?','allowed'),y2=('SIT DOWN','sit'))
YAW=dict(q3=.3,q4=.35,r3m=.3);SUS=dict(q5=.35,y2=.3);RIGHT=('q3','q4','r3m');HAPPY=('q2','r3m','y3');TREM=('q1',)
ZOOM=[('r1','make',1.35,500,300),('r1','open',1.35,500,640),('r2','fix',1.35,500,280),('r2','does',1.35,500,560),('r3','no',1.35,500,300),('r3','not',1.4,500,640),('r4','long',1.35,500,300),('r4',"they're",1.38,500,680),('r5','check',1.35,500,300),('r5','every',1.38,500,560),('y3',.35,1.34,500,560)]
