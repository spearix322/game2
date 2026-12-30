# Blocked by CORS: fixed on the server
L=[
('q1','max','max',.08,"Blocked by CORS{cores}! What is CORS{cores}?!"),
('q2','bot','bot',.1,"It sounds like a cold drink. It's a bouncer."),
('q3','max','two',.1,"But it's my own app!"),
('q4','bot','two',.12,"Your page asked another address for data. And that server didn't have you on the list."),
('q5','bot','bot',.12,"So the browser stopped the answer at the door."),
('r1','bot','s_where',.12,"The fix is on the server. Not in your page."),
('r2','bot','s_allow',.12,"Tell the server which address to let in. Yours."),
('r3','bot','s_star',.12,"Don't use a star for private data. A star means everybody."),
('r3m','max','two',.12,"Welcome in, sir!"),
('r4','bot','s_own',.12,"Not your server? Then your own backend asks, and passes it on."),
('r5','bot','s_prompt',.12,"Paste this: fix CORS{cores} on the server, and allow only my domain."),
('y1','max','max',.08,"So CORS{cores} is my friend?"),
('y2','bot','bot',.12,"A very rude friend. But yes."),
('y3','bot','s_recap',1.7,"Save this, for your next red error! And tell me, how many hours did CORS{cores} cost you?"),
]
HOOK='BLOCKED';PUNCH='what';KEY=-1
TIPS=['r1','r2','r3','r4','r5'];MOOD=[('c3','r1'),('c4','r3'),('c2','y1')]
EX=dict(q1=(-1,1,.4,0,'head'),q3=(-1,.7,.5,0,'talk'),q4=(-.8,.7,0,0,'rest'),r3m=(1,.3,0,0,'wave'),y1=(.5,.5,0,0,'talk'))
SIGN=dict(q5=('NOT ON THE LIST','stopped'),y2=('RUDE','rude'))
YAW=dict(q3=.3,q4=.35,r3m=.3);SUS=dict(q5=.45,y2=.3);RIGHT=('q3','q4','r3m');HAPPY=('q2','r3m','y2','y3');TREM=('q1',)
ZOOM=[('r1','fix',1.35,500,330),('r1','not',1.35,500,650),('r2','tell',1.35,500,330),('r2','yours',1.38,500,700),('r3','star',1.4,500,330),('r3','star#1',1.38,500,680),('r4','not',1.3,500,300),('r4','backend',1.35,500,560),('r5','fix',1.35,500,300),('r5','allow',1.38,500,600),('y3',.35,1.34,500,560)]
