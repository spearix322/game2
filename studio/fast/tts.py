import sys;sys.path[:0]=[__import__('os').environ['EP']];import ep as EPS
import onnx,os,json,sys,numpy as np,soundfile as sf
from onnx import helper,TensorProto
S=os.environ['STUDIO_WORK']+'/'
P=S+'models/k_t.onnx'
if not os.path.exists(P):
    m=onnx.load(S+'models/kokoro-v1.0.onnx');g=m.graph
    g.node.append(helper.make_node('Cast',['/encoder/Clip_output_0'],['duration'],to=TensorProto.INT64))
    g.output.append(helper.make_tensor_value_info('duration',TensorProto.INT64,None));onnx.save(m,P)
from kokoro_onnx import Kokoro
k=Kokoro(P,S+'models/voices-v1.0.bin')
# id, speaker, shot, gap after, text ; word "shown{spoken}" (_ = space in spoken)
L=EPS.L
SR=24000;out=[np.zeros(int(.12*SR))];t=.12;tl=[]
AT=getattr(EPS,'AT',{})   # optional fixed line starts, for cuts on the beat
for id_,sp,shot,gap,txt in L:
    if id_ in AT:
        z=AT[id_]-t
        if z<0: print('LATE',id_,round(z,2))
        z=max(0,int(z*SR));out.append(np.zeros(z));t+=z/SR
    if sp=='none':
        tl.append(dict(id=id_,sp=sp,shot=shot,t0=t,t1=t+gap,words=[],ph=[]));out.append(np.zeros(int(gap*SR)));t+=int(gap*SR)/SR;continue
    toks=[(w.split('{')[0]+w.split('}')[-1] if '{' in w else w, (w.split('{')[1].replace('}','').replace('_',' ') if '{' in w else w)) for w in txt.split()]
    v={'max':'am_puck','bot':'am_fenrir'}[sp]
    say=' '.join(b for a,b in toks)
    a,_,tm=k.create_timed(say,v,speed=1.02,sentence_pause=.2,clause_pause=.03)
    ph=[(x.phoneme if hasattr(x,'phoneme') else x[0], *( (x.start,x.end) if hasattr(x,'start') else x[1:3])) for x in tm]
    groups=[[]]
    for p in ph:
        if p[0]==' ': groups.append([])
        else: groups[-1].append(p)
    groups=[g for g in groups if any(c[0].isalpha() for c in g)]
    n=sum(len(b.split()) for _,b in toks)
    if len(groups)!=n: print('note merged',n,len(groups),say,''.join(p[0] for p in ph))
    FU={'ðɛɹɑːɹ':3,'noʊmɔːɹ':3,'əvə':2,'fɚðə':2,'fɔːɹɐ':3,'fɔːɹə':3,'fɚɹə':2,'fɚɹɐ':2,'wɪððə':3,'ʌɾəv':2,'aʊɾəv':3,'ɔnðə':2,'ɪnðə':2,'fɹʌmðə':4,'ɪnɐ':2,'ɪnɐn':2,'aʊɾəvðə':5,'wʊdhɐv':3,'ðætwʌn':3,'nɑːɾə':4,'nɑːɾɐ':4,'ðɪswʌn':3,'ðæɾə':3,'æɾə':2,'æɾɐ':2,'wʌzɐ':3,'wʌzə':3,'ɐtwʌns':2,'ætwʌns':2,'fɹʌmðɪ':4,'ɪzɐ':2,'ɪzə':2,'mɛnɪəv':4}  # function words the phonemizer fuses
    j=0
    while j<len(groups) and len(groups)<n:
        g=groups[j];w_=[q for q in range(len(g)) if g[q][0].isalpha() and g[q][0] not in 'ˈˌ'];h=FU.get(''.join(g[q][0] for q in w_))
        if h: groups[j:j+1]=[g[:w_[h]],g[w_[h]:]]
        j+=1
    if len(groups)!=n: print('STILL OFF',n,len(groups))
    if '-v' in sys.argv: print([''.join(p[0] for p in g)+f'@{t+g[0][1]:.2f}' for g in groups])
    words=[];i=0
    for d,b in toks:
        c=len(b.split());gs=groups[i:i+c] or [groups[-1]];i+=c
        words.append([d,t+gs[0][0][1],t+gs[-1][-1][2]])
    if sp=='bot':  # small robot colour: light ring-mod + short comb, stays intelligible
        n_=np.arange(len(a))/SR; d=int(.011*SR); c=np.concatenate([np.zeros(d),a[:-d]])
        a=.8*a+.28*c+.14*a*np.sin(2*np.pi*70*n_)
    a=a/np.sqrt(np.mean(a**2))*.1
    tl.append(dict(id=id_,sp=sp,shot=shot,t0=t,t1=t+len(a)/SR,words=words,ph=[(p[0],t+p[1],t+p[2]) for p in ph]))
    out+=[a,np.zeros(int(gap*SR))];t+=len(a)/SR+int(gap*SR)/SR
z=max(0,int((getattr(EPS,'END',0)-t)*SR));out.append(np.zeros(z));t+=z/SR
x=np.concatenate(out);sf.write(S+'w/voice.wav',np.tanh(x*1.6)/1.6*1.5,SR)
json.dump(dict(dur=t,lines=tl),open(S+'w/tl.json','w'))
print(t);[print(l['id'],round(l['t0'],2),l['sp'],l['shot'],[(w[0],round(w[1],2)) for w in l['words']][:20]) for l in tl]
