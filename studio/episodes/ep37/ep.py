# A reminder at 3 AM: UTC, time zones, summer time
L=[
('q1','max','max',.08,"My app woke a customer up! At three in the morning!"),
('q2','bot','bot',.1,"Good morning! It's nine o'clock! For us."),
('q3','max','two',.1,"Make it stop!"),
('q4','bot','two',.12,"You saved nine o'clock. But you never saved, nine o'clock where."),
('q5','bot','bot',.12,"Your server has one clock. Your users have many."),
('r1','bot','s_utc',.12,"So save every moment in UTC{U_T_C}. One clock for everybody."),
('r2','bot','s_show',.12,"Then show it in the user's own time zone. Their browser knows it."),
('r3','bot','s_zone',.12,"For reminders, save the zone's name, too. Like New York."),
('r4','bot','s_dst',.12,"Because summer time moves the clock. The name knows that. A plain number doesn't."),
('r4m','max','two',.12,"Ah. Silence."),
('r5','bot','s_test',.12,"Then test it. Set your computer to Tokyo, and look."),
('y1','max','max',.08,"So nine means nine now?"),
('y2','bot','bot',.12,"Nine means nine. Wherever you sleep."),
('y3','bot','s_recap',1.7,"Save this, before your next reminder! And tell me, what time did your app get wrong?"),
]
HOOK='3:00 AM?!';PUNCH='at';KEY=-1
TIPS=['r1','r2','r3','r4','r5'];MOOD=[('c3','r1'),('c4','r3'),('c7','r4m')]
EX=dict(q1=(-1,1,.2,0,'head'),q3=(-1,.8,.5,0,'head'),q4=(-.8,.7,0,0,'rest'),r4m=(.7,0,0,.55,'rest'),y1=(.4,.3,0,.1,'talk'))
SIGN=dict(q5=('24 ZONES','many'),y2=('ZZZ','sleep'))
YAW=dict(q3=.3,q4=.35,r4m=.3);SUS=dict(q5=.3);RIGHT=('q3','q4','r4m');HAPPY=('q2','r4m','y2','y3');TREM=('q1','q3')
ZOOM=[('r1','save',1.3,500,300),('r1','one',1.35,500,640),('r2','show',1.35,500,330),('r2','their',1.35,500,700),('r3','save',1.35,500,300),('r3','like',1.35,500,520),('r4','name',1.35,500,400),('r4','plain',1.35,500,700),('r5','set',1.35,500,330),('r5','look',1.38,500,680),('y3',.35,1.34,500,560)]
