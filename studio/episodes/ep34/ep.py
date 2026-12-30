# Perfect on the laptop, broken on the phone
L=[
('q1','max','max',.08,"It looked perfect! Then I opened it on my phone!"),
('q2','bot','bot',.1,"The menu is on the button. The button is on the moon."),
('q3','max','two',.1,"Where did my button go?!"),
('q4','bot','two',.12,"You only tested your big screen. But your users hold a small one."),
('q5','bot','bot',.12,"And they won't zoom in. They'll just leave."),
('r1','bot','s_dev',.12,"In your browser, press F twelve, and click the phone icon. That's the small version."),
('r2','bot','s_wide',.12,"Make it as narrow as a phone. Nothing should slide sideways."),
('r3','bot','s_tap',.12,"Make every button bigger. A thumb is not a mouse."),
('r3m','max','two',.12,"My thumb works again!"),
('r4','bot','s_prompt',.12,"Paste this: make every page work on a phone first, then on a big screen."),
('r5','bot','s_real',.12,"Then test it on a real phone. With one hand."),
('y1','max','max',.08,"So my laptop lied to me?"),
('y2','bot','bot',.12,"It only showed you its good side."),
('y3','bot','s_recap',1.7,"Save this, before you share your link! And tell me, what broke on your phone?"),
]
HOOK='BROKEN ON PHONE';PUNCH='then';KEY=2
TIPS=['r1','r2','r3','r4','r5'];MOOD=[('c3','r1'),('c4','r3'),('c2','y1')]
EX=dict(q1=(-1,1,.2,0,'head'),q3=(-1,1,.2,0,'talk'),q4=(-.8,.7,0,0,'rest'),r3m=(1,.5,0,0,'cheer'),y1=(-.4,.5,0,0,'talk'))
SIGN=dict(q5=('BYE!',"they'll"),y2=('GOOD SIDE','good'))
YAW=dict(q3=.3,q4=.35,r3m=.3);SUS=dict(q5=.3,y2=.3);RIGHT=('q3','q4','r3m');HAPPY=('q2','r3m','y2','y3');TREM=('q1',)
ZOOM=[('r1','press',1.35,500,300),('r1','click',1.35,500,640),('r2','narrow',1.3,500,400),('r2','nothing',1.35,500,820),('r3','every',1.35,500,330),('r3','thumb',1.35,500,640),('r4','make',1.35,500,300),('r4','then',1.35,500,680),('r5','real',1.3,500,450),('y3',.35,1.34,500,560)]
