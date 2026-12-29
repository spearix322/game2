import json,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
S=__import__('os').environ['STUDIO_WORK']+'/w/';tl=json.load(open(S+'tl.json'));FPS=24;N=int(tl['dur']*FPS);os.makedirs(S+'cap',exist_ok=True)
F=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',64);sp=27;Y=292;H=112
ch=[]
for l in [q for q in tl['lines'] if q['words']]:
    c=[];
    for j,w in enumerate(l['words']):
        c.append(w);wd=sum(F.getlength(q[0]) for q in c)+sp*(len(c)-1);nx=l['words'][j+1] if j+1<len(l['words']) else None
        if nx is None or w[0][-1] in '.!?,' or len(c)>=4 or wd+sp+F.getlength(nx[0])>800: ch.append([c,l]);c=[]
mg=[]
for c,l in ch:  # avoid one-word flashes
    if mg and mg[-1][1] is l and (len(c)==1 or len(mg[-1][0])==1):
        q=mg[-1][0]+c
        if len(q)<=5 and sum(F.getlength(a[0]) for a in q)+sp*(len(q)-1)<=860: mg[-1][0]=q;continue
    mg.append([c,l])
for k,(c,l) in enumerate(mg):
    nxt=mg[k+1][0][0][1] if k+1<len(mg) else tl['dur']
    ns=min([q['t0'] for q in tl['lines'] if q['t0']>l['t0']]+[9e9])-.07;mg[k]=(c,c[0][1]-.04,min(nxt-.04,c[-1][2]+.45,ns))
cache={}
for f in range(N):
    t=f/FPS;r=next(((k,c,a) for k,(c,a,b) in enumerate(mg) if a<=t<b),None)
    if r is None: key=None
    else:
        k,c,a=r;ac=max([j for j,w in enumerate(c) if w[1]-.03<=t] or [0]);z=min(1,.86+(t-a)*1.7);key=(k,ac,round(z,2))
    if key not in cache:
        im=Image.new('RGBA',(1080,440),(0,0,0,0))
        if key:
            ws=[F.getlength(w[0]) for w in c];W=sum(ws)+sp*(len(c)-1);x=540-W/2
            sh=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(sh).rounded_rectangle((x-42,Y-H/2+8,x+W+42,Y+H/2+8),56,fill=(0,0,0,120));im=sh.filter(ImageFilter.GaussianBlur(10));d=ImageDraw.Draw(im)
            d.rounded_rectangle((x-42,Y-H/2,x+W+42,Y+H/2),56,fill=(13,10,24,240))
            for j,w in enumerate(c):
                if j==ac: d.rounded_rectangle((x-13,Y-43,x+ws[j]+13,Y+43),26,fill=(255,122,58))
                d.text((x,Y+23),w[0],font=F,anchor='ls',fill=(20,8,4) if j==ac else (255,255,255) if j<ac else (150,144,172));x+=ws[j]+sp
            if key[2]<1: s=im.resize((int(1080*key[2]),int(440*key[2])),3);im=Image.new('RGBA',im.size,(0,0,0,0));im.paste(s,(540-s.width//2,int(Y*(1-key[2]))))
        cache[key]=im
    cache[key].save(S+f'cap/{f:05d}.png',compress_level=1)
print([' '.join(w[0] for w in c) for c,_,_ in mg])
