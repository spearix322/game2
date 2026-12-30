# Google can't find the app: noindex, Search Console, sitemap, titles
L=[
('q1','max','max',.08,"I googled my app! It doesn't exist!"),
('q2','bot','bot',.1,"Page one? No. Page ten? No. Very well hidden!"),
('q3','max','two',.1,"But it's right here!"),
('q4','bot','two',.12,"Maybe Google hasn't seen your page yet. Or your page says: don't list me."),
('q5','bot','bot',.12,"Yes. Your own code can say that."),
('r1','bot','s_noindex',.12,"Search your code for one word: noindex{no_index}. It hides the page from Google."),
('r2','bot','s_console',.12,"Then open Google Search Console. It's free. Add your site."),
('r3','bot','s_request',.12,"Paste your link at the top, and press request indexing."),
('r3m','max','two',.12,"It found me!"),
('r4','bot','s_map',.12,"Many pages? Give Google a sitemap. That's a list of all of them."),
('r5','bot','s_title',.12,"And say what your app does, in the title. Home, is not a title."),
('y1','max','max',.08,"So tomorrow I'm number one?"),
('y2','bot','bot',.12,"First, you exist. Give it days, or weeks."),
('y3','bot','s_recap',1.7,"Save this, for your next launch! And tell me, can Google find you?"),
]
HOOK='0 RESULTS';PUNCH='it';KEY=0
TIPS=['r1','r2','r3','r4','r5'];MOOD=[('c3','r1'),('c4','r3'),('c2','y1')]
EX=dict(q1=(-1,1,.2,0,'head'),q3=(-.7,.8,.2,0,'talk'),q4=(-.7,.6,0,0,'rest'),r3m=(1,.6,0,0,'cheer'),y1=(1,.6,0,0,'cheer'))
SIGN=dict(q5=('NOINDEX','code'),y2=('PATIENCE','days'))
YAW=dict(q3=.3,q4=.35,r3m=.3);SUS=dict(q5=.3,y2=.35);RIGHT=('q3','q4','r3m');HAPPY=('q2','r3m','y2','y3');TREM=('q1',)
ZOOM=[('r1','search',1.35,500,300),('r1','hides',1.35,500,680),('r2','open',1.35,500,330),('r2','add',1.35,500,640),('r3','paste',1.35,500,300),('r3','press',1.38,500,640),('r4','give',1.35,500,300),('r4',"that's",1.3,500,620),('r5','say',1.35,500,330),('r5','home',1.35,500,700),('y3',.35,1.34,500,560)]
