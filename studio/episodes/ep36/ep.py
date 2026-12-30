# Gray box instead of a link preview: Open Graph tags
L=[
('q1','max','max',.08,"I shared my app! And it's a gray box!"),
('q2','bot','bot',.1,"Very mysterious. Nobody clicked."),
('q3','max','two',.1,"Where's my picture?!"),
('q4','bot','two',.12,"When you share a link, the chat app looks for a title and a picture. Yours had none."),
('q5','bot','bot',.12,"So your big launch looked like spam."),
('r1','bot','s_tags',.12,"Add a few lines to your page. They're called Open Graph tags."),
('r2','bot','s_img',.12,"A title, a description, and one wide picture."),
('r3','bot','s_full',.12,"Use the full picture address. With https{H_T_T_P_S}, not half of it."),
('r3m','max','two',.12,"Now that's a link!"),
('r4','bot','s_prompt',.12,"Or paste this: add Open Graph tags to every page, each with its own title."),
('r5','bot','s_cache',.12,"Still gray? The app saved the old one. Facebook's Sharing Debugger can load it again."),
('y1','max','max',.08,"So I share it again?"),
('y2','bot','bot',.12,"Yes. This time, with a face."),
('y3','bot','s_recap',1.7,"Save this, before you post your link! And tell me, what does yours look like?"),
]
HOOK='GRAY BOX';PUNCH='and';KEY=3
TIPS=['r1','r2','r3','r4','r5'];MOOD=[('c3','r1'),('c4','r3'),('c2','y1')]
EX=dict(q1=(-1,1,.2,0,'head'),q3=(-1,.9,.3,0,'talk'),q4=(-.8,.6,0,0,'rest'),r3m=(1,.7,0,0,'cheer'),y1=(.7,.3,0,0,'talk'))
SIGN=dict(q5=('CLICK ME?','spam'),y2=(':)','face'))
YAW=dict(q3=.3,q4=.35,r3m=.3);SUS=dict(q2=.35,q5=.35);RIGHT=('q3','q4','r3m');HAPPY=('q2','r3m','y2','y3');TREM=('q1',)
ZOOM=[('r1','add',1.35,500,330),('r1','open',1.35,500,640),('r2',.05,1.0,500,500),('r2','picture',1.3,500,400),('r3','full',1.35,500,330),('r3','not',1.35,500,660),('r4','add',1.35,500,300),('r4','each',1.35,500,640),('r5','saved',1.35,500,330),('r5',"facebook's",1.35,500,660),('y3',.35,1.34,500,560)]
