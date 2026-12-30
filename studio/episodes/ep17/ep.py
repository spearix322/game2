# The fix loop: "it's fixed" nine times in a row
L=[
('q1','max','max',.08,"You said it's fixed! Nine times!"),
('q2','bot','bot',.1,"This time, it's really fixed!"),
('q3','max','two',.1,"Now there are two bugs!"),
('q4','bot','two',.1,"I guessed. It broke. So I guessed again, on top of my first guess."),
('q5','bot','bot',.12,"That's the fix loop. More guesses, more bugs."),
('r1','bot','s_stop',.12,"Two bad fixes? Stop! Type /rewind{slash_rewind}, and go back before the mess."),
('r2','bot','s_error',.1,"Now paste the whole error. Not just: it's broken."),
('r2m','max','max',.1,"Oh. The red text is useful?"),
('r3','bot','s_cause',.12,"Then say: find the cause first. Don't change any code yet."),
('r4','bot','s_test',.12,"Next: write a test that fails. Then fix it, until it's green."),
('r4m','max','two',.12,"The bugs are gone!"),
('y1','max','max',.08,"So, no more guessing?"),
('y2','bot','bot',.12,"No more guessing. Show me the error, and I'll show you the cause."),
('y3','bot','s_recap',1.7,"Save this, for your next bug! And tell me, how many times did you hear: it's fixed?"),
]
HOOK='FIXED? NOPE.';PUNCH=1.15;KEY=0
TIPS=['r1','r2','r3','r4'];MOOD=[('c3','r1'),('c4','r3'),('c2','r4m')]
EX=dict(q1=(-1,.3,1,0,'talk'),q3=(-1,1,0,0,'head'),q4=(-.8,.8,0,0,'rest'),r2m=(.1,.6,0,0,'talk'),r4m=(1,.6,0,0,'cheer'),y1=(.6,.2,0,0,'talk'))
SIGN=dict(q2=('FIXED!',"it's"),y2=('NO GUESSING','more'))
YAW=dict(q4=.35);SUS=dict(q4=.35,q5=.3);RIGHT=('q3','q4','r4m');HAPPY=('q2','r4m','y2','y3');TREM=('q3',)
ZOOM=[('r1','/rewind',1.35,500,240),('r1','go',1.4,500,640),('r2','whole',1.38,500,560),('r2','not',1.0,500,500),('r2',"it's",1.4,500,840),
 ('r3','find',1.35,500,330),('r3',"don't",1.38,500,620),('r4','write',1.35,500,300),('r4','then',1.0,500,500),('r4','until',1.38,500,640),('y3',.35,1.34,500,560)]
