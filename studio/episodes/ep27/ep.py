# Nine seconds for one page: the app loads everything
L=[
('q1','max','max',.08,"One page! Nine seconds! I grew a beard!"),
('q2','bot','bot',.1,"It isn't slow. It's just carrying everything."),
('q3','max','two',.1,"Is that a snail?!"),
('q4','bot','two',.12,"You show ten orders. But your app loads all fifty thousand. Every single time."),
('q5','bot','bot',.12,"And every photo, in full size."),
('r1','bot','s_net',.12,"Open the network tab, and reload. Find the biggest line."),
('r2','bot','s_page',.12,"Load twenty at a time. The rest can wait."),
('r3','bot','s_index',.12,"Search is slow? Add an index. Like the one at the back of a book."),
('r3m','max','two',.12,"Look at it go!"),
('r4','bot','s_img',.12,"Then shrink the photos. A phone doesn't need four thousand pixels."),
('r5','bot','s_prompt',.12,"Or paste this: measure the slowest page first. Then fix only that."),
('y1','max','max',.08,"So now it's fast?"),
('y2','bot','bot',.12,"Under one second. The snail is retired."),
('y3','bot','s_recap',1.7,"Save this, for your next slow page! And tell me, how slow was your worst one?"),
]
HOOK='9 SECONDS';PUNCH='nine';KEY=2
TIPS=['r1','r2','r3','r4','r5'];MOOD=[('c3','r1'),('c4','r3'),('c2','y1')]
EX=dict(q1=(-1,.8,.4,0,'head'),q3=(-.4,1,0,0,'talk'),q4=(-.6,.6,0,.1,'rest'),r3m=(1,.9,0,0,'cheer'),y1=(.7,.3,0,0,'talk'))
SIGN=dict(q5=('4000 PX','photo'),y2=('0.8 S','one'))
YAW=dict(q3=.3,q4=.35,r3m=.3);SUS=dict(q2=.4,q5=.3);RIGHT=('q3','q4','r3m');HAPPY=('r3m','y2','y3');TREM=('q1',)
ZOOM=[('r1','network',1.35,500,300),('r1','biggest',1.38,500,560),('r2','load',1.35,500,330),('r2','rest',1.35,500,680),('r3','add',1.35,500,300),('r3','back',1.35,500,680),('r4','shrink',1.35,500,300),('r4','phone',1.35,500,620),('r5','measure',1.35,500,330),('r5','then',1.38,500,600),('y3',.35,1.34,500,560)]
