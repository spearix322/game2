# Paid but still locked: Stripe webhook instead of the success page
L=[
('q1','max','max',.08,"A customer paid me! And my app said no!"),
('q2','bot','bot',.1,"The money came in. The door stayed closed."),
('q3','max','two',.1,"Money! And an angry email!"),
('q4','bot','two',.12,"They paid, and closed the tab too soon. So your thank you page never opened."),
('q5','bot','bot',.12,"And your app was waiting for that page."),
('r1','bot','s_hook',.12,"Fix it with a webhook. That's Stripe, calling your server."),
('r2','bot','s_event',.12,"Listen for one event: checkout session completed."),
('r2m','max','two',.12,"Like a doorbell!"),
('r3','bot','s_sig',.12,"Check the signature. So nobody can fake a payment."),
('r4','bot','s_once',.12,"And if the same event comes twice, unlock it only once."),
('r5','bot','s_test',.12,"Test it first. Stripe listen sends events to your laptop."),
('y1','max','max',.08,"So they can close the page?"),
('y2','bot','bot',.12,"Let them close it. The bell still rings!"),
('y3','bot','s_recap',1.7,"Save this, before your first sale! And tell me, what broke on your first payment?"),
]
HOOK='PAID. LOCKED.';PUNCH=1.4;KEY=3
TIPS=['r1','r2','r3','r4','r5'];MOOD=[('c3','r1'),('c4','r3'),('c2','y1')]
EX=dict(q1=(-1,1,.2,0,'head'),q3=(-.4,1,0,0,'talk'),q4=(-1,1,0,0,'rest'),r2m=(1,.4,0,0,'cheer'),y1=(.5,.2,.2,0,'talk'))
SIGN=dict(q5=('STILL WAITING','waiting'),y2=('DING DONG','bell'))
YAW=dict(q3=.3,q4=.4,r2m=.3);SUS=dict(q2=.4,q4=.4);RIGHT=('q3','q4','r2m');HAPPY=('r2m','y2','y3');TREM=('q1',)
ZOOM=[('r1','webhook',1.3,500,300),('r1','calling',1.35,500,640),('r2','one',1.3,500,280),('r2','completed',1.35,500,680),
 ('r3','signature',1.35,500,300),('r3','nobody',1.38,500,640),('r4','twice',1.35,500,380),('r4','only',1.38,500,700),('r5','stripe',1.35,500,280),('r5','laptop',1.35,500,640),('y3',.35,1.34,500,560)]
