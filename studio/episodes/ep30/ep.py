# Emails land in spam: SPF, DKIM, DMARC
L=[
('q1','max','max',.08,"Nobody got my emails! They're all in spam!"),
('q2','bot','bot',.1,"Congratulations, you won! Oh. That one was yours?"),
('q3','max','two',.1,"That was my welcome email!"),
('q4','bot','two',.12,"Gmail asked: who really sent this? And your domain had no answer."),
('q5','bot','bot',.12,"No papers. No inbox."),
('r1','bot','s_domain',.12,"Send from your own domain. Not from a free Gmail address."),
('r2','bot','s_spf',.12,"Then add three records. SPF{S_P_F} says who may send for you."),
('r3','bot','s_dkim',.12,"DKIM{dee_kim} signs it. So nobody can change it on the way."),
('r4','bot','s_dmarc',.12,"And DMARC{dee_mark} says what to do with the fakes."),
('r4m','max','two',.12,"It has a stamp now!"),
('r5','bot','s_test',.12,"Your email service gives you all three. Paste them in, and send yourself a test."),
('y1','max','max',.08,"So I'm not spam anymore?"),
('y2','bot','bot',.12,"Your emails aren't. Your jokes, maybe."),
('y3','bot','s_recap',1.7,"Save this, before your next email! And tell me, where did your last one land?"),
]
HOOK='ALL IN SPAM';PUNCH="they're";KEY=0
TIPS=['r1','r2','r3','r4','r5'];MOOD=[('c3','r1'),('c4','r3'),('c2','r4m')]
EX=dict(q1=(-1,1,.2,0,'head'),q3=(-1,.8,.3,0,'talk'),q4=(-.8,.7,0,0,'rest'),r4m=(1,.6,0,0,'cheer'),y1=(.6,.3,0,0,'talk'))
SIGN=dict(q5=('WHO ARE YOU?','no'),y2=('HA. HA.','jokes'))
YAW=dict(q3=.3,q4=.35,r4m=.3);SUS=dict(q5=.35,y2=.4);RIGHT=('q3','q4','r4m');HAPPY=('q2','r4m','y2','y3');TREM=('q1',)
ZOOM=[('r1','send',1.35,500,330),('r1','not',1.35,500,640),('r2','three',1.3,500,330),('r2','who',1.35,500,600),('r3','signs',1.35,500,330),('r3','nobody',1.38,500,680),('r4','what',1.35,500,400),('r4','fakes',1.38,500,700),('r5','paste',1.35,500,400),('r5','test',1.38,500,800),('y3',.35,1.34,500,560)]
