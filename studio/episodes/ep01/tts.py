import onnx,os,json,sys,numpy as np,soundfile as sf
from onnx import helper,TensorProto
S=__import__('os').environ['STUDIO_WORK']+'/'
P=S+'models/k_t.onnx'
if not os.path.exists(P):
    m=onnx.load(S+'models/kokoro-v1.0.onnx');g=m.graph
    g.node.append(helper.make_node('Cast',['/encoder/Clip_output_0'],['duration'],to=TensorProto.INT64))
    g.output.append(helper.make_tensor_value_info('duration',TensorProto.INT64,None));onnx.save(m,P)
from kokoro_onnx import Kokoro
k=Kokoro(P,S+'models/voices-v1.0.bin')
# speaker, shot, gap after, text ; word "shown{spoken}" (_ = space in spoken)
L=[
('max','max',.12,"My AI says the button works. It does not work!"),
('bot','bot',.15,"Well... I've never actually seen your app."),
('max','max',.12,"Wait. You've been coding blind?!"),
('bot','two',.15,"Yep. I write code, you paste me the errors. You're my eyes."),
('max','max',.12,"So how do I give you your own?"),
('bot','bot',.2,"One command. Playwright MCP{em_see_pee}. It plugs a real browser into me."),
('bot','s1',1.1,"Step one. Open your terminal, and paste this line."),
('bot','s2',.6,"Step two. Start Claude Code, type /mcp{slash_em_see_pee}, and check that it says connected."),
('bot','s3',.5,"Step three. Just ask. Open my app, click sign up, read the console, and fix what breaks."),
('max','max',.1,"And then what?"),
('bot','s4',.2,"I open the page. I click. I see the error. I fix it. Then I test it again."),
('max','two',.12,"So, no more copy-pasting errors?"),
('bot','bot',.2,"Nope! But give me a test account, never your real passwords."),
('max','max',.15,"So don't describe the bug. Let your AI see it!"),
('bot','two',.7,"Save this. Now go build something."),
]
SR=24000;out=[np.zeros(int(.12*SR))];t=.12;tl=[]
for sp,shot,gap,txt in L:
    toks=[(w.split('{')[0]+w.split('}')[-1] if '{' in w else w, (w.split('{')[1].replace('}','').replace('_',' ') if '{' in w else w)) for w in txt.split()]
    v={'max':'am_puck','bot':'am_fenrir'}[sp]
    say=' '.join(b for a,b in toks)
    a,_,tm=k.create_timed(say,v,speed=1.08 if sp=='max' else 1.1,sentence_pause=.12,clause_pause=.03)
    ph=[(x.phoneme if hasattr(x,'phoneme') else x[0], *( (x.start,x.end) if hasattr(x,'start') else x[1:3])) for x in tm]
    groups=[[]]
    for p in ph:
        if p[0]==' ': groups.append([])
        else: groups[-1].append(p)
    groups=[g for g in groups if any(c[0].isalpha() for c in g)]
    n=sum(len(b.split()) for _,b in toks)
    if len(groups)!=n: print('note merged',n,len(groups),say,''.join(p[0] for p in ph))
    for a_,b_ in (('does','not'),('that','it'),('no','more')):
        fl=[q.strip('.,!?').lower() for _,b in toks for q in b.split()]
        for j in range(len(fl)-1):
            if fl[j]==a_ and fl[j+1]==b_ and len(groups)<n:
                g=groups[j];h=max(1,len(g)//2);groups[j:j+1]=[g[:h],g[h:]]
    words=[];i=0
    for d,b in toks:
        c=len(b.split());gs=groups[i:i+c] or [groups[-1]];i+=c
        words.append([d,t+gs[0][0][1],t+gs[-1][-1][2]])
    if sp=='bot':  # small robot colour: light ring-mod + short comb, stays intelligible
        n_=np.arange(len(a))/SR; d=int(.011*SR); c=np.concatenate([np.zeros(d),a[:-d]])
        a=.8*a+.28*c+.14*a*np.sin(2*np.pi*70*n_)
    a=a/np.sqrt(np.mean(a**2))*.1
    tl.append(dict(sp=sp,shot=shot,t0=t,t1=t+len(a)/SR,words=words,ph=[(p[0],t+p[1],t+p[2]) for p in ph]))
    out+=[a,np.zeros(int(gap*SR))];t+=len(a)/SR+int(gap*SR)/SR
x=np.concatenate(out);sf.write(S+'w/voice.wav',np.tanh(x*1.6)/1.6*1.5,SR)
json.dump(dict(dur=t,lines=tl),open(S+'w/tl.json','w'))
print(t);[print(round(l['t0'],2),l['sp'],l['shot'],[(w[0],round(w[1],2)) for w in l['words']][:20]) for l in tl]
