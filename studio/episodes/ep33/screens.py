from kit import *
def s_check(t,l):
    im,d=base('My plan');a=wt(l,'check');w=wt(l,'who');h=wt(l,'how');row(d,270,'Database','Free',t-a,2,80,96,76,False);row(d,510,'Backups','none?',t-w,0,80,96,76,False);row(d,750,'How often','never?',t-h,0,80,96,76,False);return im
def s_dump(t,l):
    im,d=base('Terminal');a=wt(l,'nobody');b=wt(l,'on');say(d,190,'# the data',t-b+.1,58,GY,True);edit(d,240,510,'supabase db dump\n --data-only -f d.sql',t-b,1.1,62);say(d,600,'# the tables',t-b-.7,58,GY,True)
    if t>b+.7: edit(d,650,800,'supabase db dump -f s.sql',t-b-.75,.5,56)
    big(d,t-l['t1']+.1,835,950,'✓ 2 files',1,70);return im
def s_else(t,l):
    im,d=base('Where is the copy?');a=wt(l,'keep');n=wt(l,'not');row(d,230,'Another cloud','✓',t-a,1,76,76,90,False);row(d,415,'Your own disk','✓',t-wt(l,'somewhere'),1,76,76,90,False);row(d,700,'Same database','✗',t-n,0,76,90,90,False);return im
def s_restore(t,l):
    im,d=base('Test project');a=wt(l,'test');h=wt(l,'only');u=e3((t-a-.1)/1.4);say(d,200,'Restoring...',t-a,70,WH);d.rounded_rectangle((44,270,956,350),40,fill=PN);d.rounded_rectangle((44,270,44+max(80,int(912*u)),350),40,fill=GO);row(d,480,'Rows back',f'{int(4812*u):,}',t-a-.2,1 if u>.98 else 2,76,80,84,False);big(d,t-h+.05,650,860,'Never tested = hope',0,84);return im
def s_before(t,l):
    im,d=base('Before a big change');a=wt(l,'before');row(d,260,'1. Backup','✓',t-wt(l,'big')+.1,1,84,92,90,False);row(d,480,'2. Change','',t-wt(l,'change')+.05,2,84,92,90,False);big(d,t-wt(l,'fresh')+.05,660,860,'Fresh copy first',4,100);return im
def s_recap(t,l):
    im,d=base('Backup checklist');rows(im,d,t,l['t0'],(('Your plan','who makes them?'),('db dump','make one yourself'),('Keep it','somewhere else'),('Restore','test it once'),('Big change?','fresh one first')));return im
def draw(sh,t): return globals()[sh](t,LN[sh])
