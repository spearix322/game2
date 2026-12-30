# 5,000 fake signups: Turnstile, server check, limits, email confirmation
L=[
('q1','max','max',.08,"Five thousand new users! In one night! I'm famous!"),
('q2','bot','bot',.1,"Congratulations. They're all robots."),
('q3','max','two',.1,"But they look so happy!"),
('q4','bot','two',.12,"Your sign up form has no guard. So one script filled it in, all night long."),
('q5','bot','bot',.12,"Fake users. Real bills."),
('r1','bot','s_guard',.12,"Put a guard on the form. Cloudflare Turnstile has a free plan."),
('r2','bot','s_server',.12,"Check its answer on your server. Or bots just walk around it."),
('r3','bot','s_limit',.12,"Then set a limit. Like five signups an hour, from one address."),
('r3m','max','two',.12,"Not today, robots!"),
('r4','bot','s_email',.12,"New user? First, they confirm the email. Then they can start."),
('r5','bot','s_clean',.12,"And clean your list. Look first. Delete second."),
('y1','max','max',.08,"So how many real users do I have?"),
('y2','bot','bot',.12,"Four. And one of them is your mom."),
('y3','bot','s_recap',1.7,"Save this, before you launch! And tell me, how many of your users were real?"),
]
HOOK='5,000 USERS!';PUNCH="i'm";KEY=3
TIPS=['r1','r2','r3','r4','r5'];MOOD=[('c3','r1'),('c4','r3'),('c2','y1')]
EX=dict(q1=(1,1,0,0,'cheer'),q3=(-.2,.9,0,0,'talk'),q4=(-.9,.9,0,0,'rest'),r3m=(.8,.1,.4,0,'cheer'),y1=(-.3,.5,0,0,'talk'))
SIGN=dict(q5=('0 REAL','fake'),y2=('HI, MOM!','mom'))
YAW=dict(q3=.3,q4=.35,r3m=.3);SUS=dict(q2=.4,q5=.3);RIGHT=('q3','q4','r3m');HAPPY=('q2','y2','y3');TREM=()
ZOOM=[('r1','put',1.3,500,330),('r1','cloudflare',1.35,500,600),('r2','check',1.35,500,300),('r2','bots',1.35,500,640),('r3','five',1.35,500,330),('r3','one',1.35,500,680),('r4','first',1.35,500,330),('r4','then',1.35,500,680),('r5','look',1.35,500,300),('r5','delete',1.35,500,680),('y3',.35,1.34,500,560)]
