# Five clicks, five orders: idempotency
L=[
('q1','max','max',.08,"She clicked five times! We sent five pizzas!"),
('q2','bot','bot',.1,"Five clicks. Five charges. I'm very fast."),
('q3','max','two',.1,"Who eats five pizzas?!"),
('q4','bot','two',.12,"The page was slow. So she clicked again. And every click was a new order."),
('q5','bot','bot',.12,"Your app never asked: didn't we just do this?"),
('r1','bot','s_btn',.12,"First, turn the button off after one click. And show: working on it."),
('r2','bot','s_key',.12,"That's not enough. So give every order its own key."),
('r3','bot','s_server',.12,"Same key twice? The server says: I have that one."),
('r3m','max','two',.12,"One pizza! Beautiful!"),
('r4','bot','s_stripe',.12,"Stripe can do this too. It's called an idempotency key."),
('r5','bot','s_test',.12,"Then test it. Click like you're angry."),
('y1','max','max',.08,"And the other four?"),
('y2','bot','bot',.12,"I don't eat. But you look hungry."),
('y3','bot','s_recap',1.7,"Save this, before your first order! And tell me, what did you buy twice?"),
]
HOOK='5 PIZZAS?!';PUNCH='we';KEY=4
TIPS=['r1','r2','r3','r4','r5'];MOOD=[('c3','r1'),('c4','r3'),('c5','y1')]
EX=dict(q1=(-1,1,.2,0,'head'),q3=(-.6,1,.2,0,'talk'),q4=(-.7,.8,0,0,'rest'),r3m=(1,.6,0,0,'cheer'),y1=(.3,.6,0,0,'talk'))
SIGN=dict(q5=('AGAIN?',"didn't"),y2=('YUM?','hungry'))
YAW=dict(q3=.3,q4=.35,r3m=.3);SUS=dict(q5=.3,y2=.3);RIGHT=('q3','q4','r3m');HAPPY=('q2','r3m','y2','y3');TREM=('q1',)
ZOOM=[('r1','turn',1.35,500,330),('r1','show',1.38,500,640),('r2','give',1.35,500,300),('r2','own',1.35,500,560),('r3','same',1.35,500,300),('r3','server',1.38,500,700),('r4','stripe',1.35,500,300),('r4','called',1.35,500,560),('r5','click',1.35,500,300),('r5','angry',1.4,500,700),('y3',.35,1.34,500,560)]
