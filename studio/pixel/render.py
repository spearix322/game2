# render.py still <t,t,..> <out.jpg> | render.py <part> <parts> <out.mp4>
import sys,os,subprocess,numpy as np
sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.environ['EP']]
from PIL import Image
import scenes as SC,pix
FPS=30;N=int(pix.D*FPS)
def big(im):
    a=np.repeat(np.repeat(np.array(im),5,0),5,1).astype(np.uint16);a[4::5]=a[4::5]*236//256;a[:,4::5]=a[:,4::5]*246//256;return a.astype(np.uint8)
if sys.argv[1]=='still':
    T=[float(x) for x in sys.argv[2].split(',')];c=min(8,len(T));o=Image.new('RGB',(c*222,-(-len(T)//c)*390))
    for k,t in enumerate(T): o.paste(SC.draw(t),((k%c)*222,(k//c)*390))
    o.save(sys.argv[3]);sys.exit()
p,n=int(sys.argv[1]),int(sys.argv[2]);a,b=N*p//n,N*(p+1)//n
q=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r {FPS} -i - -c:v libx264 -preset veryfast -threads 1 -crf 8 -pix_fmt yuv420p'.split()+[sys.argv[3]],stdin=subprocess.PIPE)
for f in range(a,b): q.stdin.write(big(SC.draw(f/FPS)).tobytes())
q.stdin.close();sys.exit(q.wait())
