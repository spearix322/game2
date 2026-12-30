# No backup: free plans, dump, restore test
L=[
('q1','max','max',.08,"My database is empty! Where's the backup?!"),
('q2','bot','bot',.1,"What backup?"),
('q3','max','two',.1,"Please say you're joking!"),
('q4','bot','two',.12,"One wrong command, and the table was gone. And your free plan makes no backups."),
('q5','bot','bot',.12,"No copy. No way back."),
('r1','bot','s_check',.12,"Check your plan today. Who makes backups? And how often?"),
('r2','bot','s_dump',.12,"Nobody? Then make one yourself. On Supabase{soopa_base}, it's two short commands."),
('r3','bot','s_else',.12,"Keep the copy somewhere else. Not next to the original."),
('r3m','max','two',.12,"Now I have two!"),
('r4','bot','s_restore',.12,"Then test it. A backup you never restored, is only a hope."),
('r5','bot','s_before',.12,"And before every big change, make a fresh one."),
('y1','max','max',.08,"So my data is safe now?"),
('y2','bot','bot',.12,"The new data is. The old data is a memory."),
('y3','bot','s_recap',1.7,"Save this, and make a backup today! And tell me, when was your last one?"),
]
HOOK='0 ROWS LEFT';PUNCH="where's";KEY=-2
TIPS=['r1','r2','r3','r4','r5'];MOOD=[('c3','r1'),('c4','r3'),('c2','y1')]
EX=dict(q1=(-1,1,.2,0,'head'),q3=(-1,1,0,0,'talk'),q4=(-1,.8,0,0,'head'),r3m=(1,.5,0,0,'cheer'),y1=(.7,.3,0,0,'talk'))
SIGN=dict(q5=('NO COPY','no'),y2=('R.I.P.','memory'))
YAW=dict(q3=.3,q4=.35,r3m=.3);SUS=dict(q2=.3,q5=.35);RIGHT=('q3','q4','r3m');HAPPY=('q2','r3m','y3');TREM=('q1','q3')
ZOOM=[('r1','check',1.35,500,330),('r1','how',1.35,500,680),('r2','nobody',1.3,500,300),('r2','two',1.35,500,480),('r3','keep',1.3,500,360),('r3','not',1.35,500,700),('r4','test',1.35,500,300),('r4','only',1.38,500,680),('r5','before',1.35,500,300),('r5','fresh',1.38,500,680),('y3',.35,1.34,500,560)]
