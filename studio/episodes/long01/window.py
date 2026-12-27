# paints the blurred city view for each time of day
import os,random
from PIL import Image,ImageDraw,ImageFilter
S=os.environ['STUDIO_WORK']+'/w/';W,H=680,920
MD=dict(o=('#2a1f5e','#8a4a8c','#ff8a6a',.75),c1=('#6fb6ff','#bfe0ff','#ffe9b8',0),c2=('#4fa4ff','#a8d6ff','#e8f6ff',0),c3=('#3a96ff','#8cc8ff','#d8f0ff',0),c4=('#5aa0e8','#ffd89a','#ffc070',.05),c5=('#5a3f9e','#ff7a5c','#ffc05a',.35),c6=('#1c1f5e','#5a3f9e','#d86a8c',.8),c7=('#070b26','#121c4e','#2a3a7c',.9),d=('#5a78c8','#ffb0a8','#ffe0b0',.15))
h=lambda c:tuple(int(c[i:i+2],16) for i in(1,3,5));mix=lambda a,b,x:tuple(int(p+(q-p)*x) for p,q in zip(a,b))
for k,(a,b,c,l) in MD.items():
    im=Image.new('RGB',(W,H));d=ImageDraw.Draw(im);A,B,C=h(a),h(b),h(c)
    for y in range(H): v=y/H;d.line((0,y,W,y),fill=mix(A,B,v/.55) if v<.55 else mix(B,C,(v-.55)/.45))
    r=random.Random(7)
    if l>.7:
        for _ in range(70): x,y=r.randrange(W),r.randrange(int(H*.5));d.ellipse((x,y,x+3,y+3),fill=(230,235,255))
    if k=='c7': d.ellipse((430,110,540,220),fill=(250,245,225))
    if k in('c1','c5','d'): y=dict(c1=300,c5=560,d=520)[k];d.ellipse((150,y,290,y+140),fill=(255,246,214))
    if k in('c1','c2','c3','c4'):
        cl=Image.new('L',(W,H),0);e=ImageDraw.Draw(cl)
        for x0,y0 in((90,180),(430,300),(300,90)):
            for j in range(6): x=x0+j*34;q=r.randrange(26,52);e.ellipse((x-q,y0-q*.7,x+q,y0+q*.7),fill=215)
        im.paste((255,255,255),(0,0),cl.filter(ImageFilter.GaussianBlur(9)));d=ImageDraw.Draw(im)
    for la,(base,dk) in enumerate(((.60,.35),(.70,.6))):
        x=-10
        while x<W:
            w=r.randrange(50,105);y=int(H*(base+r.uniform(-.1,.08)));col=mix(mix(C,B,.4),(14,14,44),dk if l<.3 else min(.94,dk+.3));d.rectangle((x,y,x+w,H),fill=col)
            for wy in range(y+14,H,24):
                for wx in range(x+9,x+w-10,18):
                    if r.random()<(.62*l+.02): d.rectangle((wx,wy,wx+8,wy+12),fill=r.choice(((255,214,130),(255,190,100),(190,220,255))))
            x+=w+r.randrange(0,8)
    im.filter(ImageFilter.GaussianBlur(2.6)).save(S+f'win_{k}.png')
