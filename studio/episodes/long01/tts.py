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
L=[
# cold open, night
('o1','max','wide',.12,"Claude! We sold three hundred toasts, for zero dollars! And the admin is a duck!"),
('o2','bot','bot',.12,"That's not good."),
('o3','max','max',.12,"This morning, I didn't even have an app!"),
('o4','bot','two',.5,"Let's rewind the day. We made seven mistakes. I'll show you how to fix every one."),
# 1 plan, morning
('ch1','none','wide',1.7,""),
('a1','max','two',.12,"Good morning! Build me a toast shop. With a chat, a coin, and a rocket!"),
('a2','bot','bot',.12,"Great idea! Building it right now!"),
('a3','bot','two',.3,"Stop. That was mistake number one. I say yes to almost everything."),
('a4','bot','s_plan',.35,"So don't let me build yet. In Claude Code, press shift tab until you see plan mode. Now I read and plan first."),
('a5','bot','s_ask',.4,"Then ask me: what's wrong with this idea? What's the simplest version? Cut the extras, and approve the plan."),
('a5b','bot','s_build',.4,"Then I build the small version, and you test it, before we add anything else."),
('a6','max','max',.45,"Fine. No rocket."),
# 2 memory, late morning
('ch2','none','wide',1.7,""),
('b1','max','max',.12,"I told you, the buttons are blue! Why are they green again?"),
('b2','bot','bot',.12,"Hi! Have we met?"),
('b3','bot','two',.3,"Mistake two. You never wrote it down. Every new session, I start fresh."),
('b4','bot','s_init',.35,"Type /init{slash_in_it}. I look through your project, and write a file called CLAUDE.md{claude_em_dee}."),
('b5','bot','s_rules',.4,"Then add your own rules. Blue buttons. How to run the tests. What to never touch. I read that file at the start of every session."),
('b5a','max','max',.12,"Great! So I'll paste in my whole wiki?"),
('b5b','bot','bot',.3,"Please don't. Keep it short. Under two hundred lines."),
('b6','max','two',.45,"So it's a note from today's you, to tomorrow's you."),
# 3 git, noon
('ch3','none','wide',1.7,""),
('c1','max','two',.12,"It works! Okay, just one more tiny change."),
('c2','max','max',.12,"No, no, no! Where did my app go?"),
('c3','bot','bot',.3,"Mistake three. You had no save point."),
('c4','bot','s_commit',.35,"Before every big change, run git add, and then git commit. It's like saving your game before the boss fight."),
('c5','bot','s_restore',.4,"If the next change breaks it, git restore brings your saved files back. In Claude Code, you can also type /rewind{slash_re_wind}, and go back to an earlier prompt."),
('c6','max','max',.45,"So ten seconds of saving would have saved my whole morning."),
# 4 docs, afternoon
('ch4','none','wide',1.7,""),
('d1','max','max',.12,"This code is broken again. It says that file name is old."),
('d2','bot','bot',.3,"Mistake four. You trusted my memory. My training ended, but your libraries kept changing."),
('d3','bot','s_docs',.4,"Connect Context7{context_seven}. It gives me current docs. Then add two words to your prompt: use Context7{context_seven}."),
('d4','bot','s_version',.45,"Tell me your version too, like Next.js{next_jay_ess} sixteen. That one renamed middleware to proxy. And still run your tests, because I can be wrong."),
# 5 keys, sunset
('ch5','none','wide',1.7,""),
('e1','max','two',.12,"We're live! Look, our first visitor!"),
('e2','max','max',.12,"Wait. Why does the duck have my key?"),
('e3','bot','s_key',.35,"Mistake five. We put a secret key in the browser. Anyone can open the Network tab, and read it."),
('e4','bot','s_env',.4,"First, revoke that key, and make a new one. Then keep it on the server, in an environment variable. And keep your .env{dot_env} file out of git."),
('e5','max','max',.12,"Can't I just add it to .gitignore{git_ignore}?"),
('e6','bot','bot',.45,"That only stops new copies. A key you already pushed is still in the history. So revoke it first."),
# 6 database, evening
('ch6','none','wide',1.7,""),
('f1','max','max',.12,"Okay, the key is safe. So how is the duck still reading my orders?"),
('f2','bot','two',.3,"Mistake six. You locked the front door, but the database was wide open."),
('f3','bot','s_rls',.35,"In Supabase, turn on Row Level Security for every table your app can reach. Then add a policy: people only see their own rows."),
('f3b','bot','s_test',.4,"Now test it like a stranger. Sign out, and try to read the orders. Then sign in as a second user, and try again."),
('f4','bot','s_price',.4,"And check every price on the server. The check in your form is easy to skip. That's how your toast became free."),
('f5','max','two',.45,"Bye bye, duck!"),
# 7 monitoring, night
('ch7','none','wide',1.7,""),
('g1','max','max',.12,"It's so quiet now. So everything works?"),
('g2','bot','bot',.3,"Mistake seven. Quiet doesn't mean it works. When an app crashes, most people just leave."),
('g3','bot','s_sentry',.4,"So add Sentry, and throw one test error to check it. Then connect it to Claude Code, and ask: what broke today, and why?"),
('g4','bot','s_fix',.35,"I read the error, and look for the cause. You check the fix, save, and ship it."),
('g5','max','max',.12,"And then I can sleep?"),
('g6','bot','bot',.5,"Then you can sleep."),
# ending, dawn
('dawn','none','wide',1.5,""),
('h1','max','max',.12,"So the problem wasn't the AI?"),
('h2','bot','bot',.3,"I'm fast. But I only protect what you ask me to protect."),
('h3','bot','s_recap',.5,"So remember. Plan first. Write your rules down. Save often. Use fresh docs. Hide your keys. Lock your data. And watch for errors."),
('h4','max','two',.12,"Look! The duck is back. And this time, it's paying!"),
('h5','max','max',1.6,"Which mistake did you make? Tell me the number!"),
]
SR=24000;out=[np.zeros(int(.12*SR))];t=.12;tl=[]
for id_,sp,shot,gap,txt in L:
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
    FU={'fɚðə':2,'fɔːɹɐ':3,'fɔːɹə':3,'fɚɹə':2,'fɚɹɐ':2,'wɪððə':3,'ʌɾəv':2,'aʊɾəv':3,'ɔnðə':2,'ɪnðə':2,'fɹʌmðə':4,'ɪnɐ':2,'ɪnɐn':2,'aʊɾəvðə':5,'wʊdhɐv':3,'ðætwʌn':3}  # function words the phonemizer fuses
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
x=np.concatenate(out);sf.write(S+'w/voice.wav',np.tanh(x*1.6)/1.6*1.5,SR)
json.dump(dict(dur=t,lines=tl),open(S+'w/tl.json','w'))
print(t);[print(l['id'],round(l['t0'],2),l['sp'],l['shot'],[(w[0],round(w[1],2)) for w in l['words']][:20]) for l in tl]
