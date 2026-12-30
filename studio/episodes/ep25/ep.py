# Works on my laptop, dead online: missing environment variables
L=[
('q1','max','max',.08,"It works on my laptop! Online, it's dead!"),
('q2','bot','bot',.1,"Works on my machine. The oldest joke in coding."),
('q3','max','two',.1,"It flew! For one second!"),
('q4','bot','two',.12,"Your secret keys live in a file, on your laptop. And that file stayed home."),
('q5','bot','bot',.12,"So your app woke up online, with no keys."),
('r1','bot','s_log',.12,"Open the logs on your host. Read the first red line."),
('r2','bot','s_env',.12,"Missing key? Add it in your host's environment variables."),
('r3','bot','s_deploy',.12,"Then deploy again. On Vercel{ver_sell}, the old version never sees the new key."),
('r3m','max','two',.12,"It's flying! And it's still flying!"),
('r4','bot','s_list',.12,"Not sure what's missing? Paste this: list every environment variable my app needs."),
('r5','bot','s_build',.12,"And next time, run the build at home first."),
('y1','max','max',.08,"So it was never broken?"),
('y2','bot','bot',.12,"It forgot its keys. Like you, every morning."),
('y3','bot','s_recap',1.7,"Save this, before your next deploy! And tell me, what broke when you went live?"),
]
HOOK='DEAD ONLINE';PUNCH='online';KEY=2
TIPS=['r1','r2','r3','r4','r5'];MOOD=[('c3','r1'),('c4','r3'),('c2','y1')]
EX=dict(q1=(-1,1,.2,0,'head'),q3=(-.9,.9,0,0,'talk'),q4=(-.8,.8,0,0,'rest'),r3m=(1,.7,0,0,'cheer'),y1=(.2,.5,0,0,'talk'))
SIGN=dict(q5=('NO KEYS','no'),y2=('KEYS?','keys'))
YAW=dict(q3=.3,q4=.35,r3m=.3);SUS=dict(q5=.3,y2=.35);RIGHT=('q3','q4','r3m');HAPPY=('q2','r3m','y2','y3');TREM=('q1',)
ZOOM=[('r1','open',1.3,500,260),('r1','first',1.38,500,520),('r2','missing',1.35,500,300),('r2','add',1.35,500,580),('r3','deploy',1.35,500,330),('r3','old',1.35,500,680),('r4','list',1.35,500,300),('r4','my',1.35,500,680),('r5','run',1.35,500,300),('r5','first',1.38,500,680),('y3',.35,1.34,500,560)]
