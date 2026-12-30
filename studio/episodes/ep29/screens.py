from kit import *
def fold(d,x,y,w,h,c,n,U):
    if U<=0: return
    y+=int(40*(1-e3(U/.22)));d.rounded_rectangle((x,y,x+w*.45,y+60),18,fill=c);d.rounded_rectangle((x,y+34,x+w,y+h),26,fill=c);d.text((x+w/2,y+h*.58),n,font=i(74),fill=(20,16,30) if c!=(47,107,255) else WH,anchor='mm')
def s_tree(t,l):
    im,d=base('Your project');a=wt(l,'give');fold(d,60,190,400,330,OR,'login',t-a);fold(d,540,190,400,330,(47,107,255),'payments' if 0 else 'pay',t-a-.3);d.text((260,590),'Claude 1',font=i(60),fill=GY,anchor='mm') if t>a+.1 else 0;d.text((740,590),'Claude 2',font=i(60),fill=GY,anchor='mm') if t>a+.4 else 0
    big(d,t-wt(l,'worktree')+.05,690,890,'git worktree',4,110,True);return im
def s_cmd(t,l):
    im,d=base('Terminal');a=wt(l,'claude');edit(d,150,440,'claude --worktree\n login',t-a+.05,1.5,78);b=wt(l,'name');row(d,620,'New folder','✓',t-b,1,72,68,84,False);row(d,790,'New branch','✓',t-b-.2,1,72,68,84,False);return im
def s_split(t,l):
    im,d=base('Who does what');row(d,280,'Claude 1','login',t-wt(l,'login')+.1,1,80,110,76,False);row(d,560,'Claude 2','payments',t-wt(l,'payments')+.1,1,80,110,76,False);big(d,t-l['t1']+.2,730,890,'Not the same files',2,76);return im
def s_env(t,l):
    im,d=base('New folder');a=wt(l,'new');b=wt(l,'tell');row(d,230,'app/','✓',t-a,1,74,72,80);row(d,400,'.env','missing',t-wt(l,'secret')+.1,0,74,72,66);say(d,560,'.worktreeinclude',t-b+.1,68,GY,True)
    if t>b-.1: edit(d,620,800,'.env',t-b-.1,.4,100,OR)
    return im
def s_merge(t,l):
    im,d=base('Bring it together');a=wt(l,'merge');b=wt(l,'then');row(d,220,'Merge login','✓',t-a+.05,1,72,72,80,False);row(d,390,'Test it','✓',t-wt(l,'test')+.05,1,72,72,80,False);row(d,560,'Merge payments','✓',t-b,1,72,72,80,False);big(d,t-l['t1']+.2,700,890,'Both saved',1,110);return im
def s_recap(t,l):
    im,d=base('Two Claudes, no fight');rows(im,d,t,l['t0'],(('Worktree','own folder each'),('--worktree','plus a name'),('Split','different files'),('.env','copy your keys'),('Merge','one by one')));return im
def draw(sh,t): return globals()[sh](t,LN[sh])
