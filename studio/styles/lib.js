const q=new URLSearchParams(location.search),ST=q.get('s'),SC=q.get('c');const O=[];const a=s=>O.push(s);
// shared geometry; every style paints it through its own CSS classes
const HAIR='M-160,-5 A52,52 0 0 1 -178,-88 A62,62 0 0 1 -122,-176 A70,70 0 0 1 -18,-214 A66,66 0 0 1 92,-196 A62,62 0 0 1 170,-112 A54,54 0 0 1 160,-5 Q140,-66 78,-92 Q30,-64 -22,-96 Q-70,-62 -104,-84 Q-146,-58 -160,-5Z';
function limb(d,w,c){return `<path d="${d}" class="lo ${c}" style="stroke-width:${w}"/><path d="${d}" class="li ${c}" style="stroke-width:${w-(ST=='neon'?12:16)}"/>`}
function hand(x,y,r,s=1){let f='';for(let k=0;k<4;k++)f+=`<rect x="${-46+k*24}" y="-84" width="23" height="62" rx="11.5" class="skin ln" transform="rotate(${(k-1.5)*9})"/>`;return `<g transform="translate(${x},${y}) rotate(${r}) scale(${s})">${f}<rect x="42" y="-34" width="52" height="24" rx="12" class="skin ln" transform="rotate(-28 42 -20)"/><circle r="47" class="skin ln"/></g>`}
function max(x,y,s,o={}){let m='';
 const e=o.eye||[0,0],mouth={shock:'<path d="M-46,82 Q0,44 46,82 Q52,146 0,148 Q-52,146 -46,82Z" class="mo ln"/><path d="M-26,128 Q0,104 26,128 Q14,146 0,146 Q-14,146 -26,128Z" class="to"/>',smile:'<path d="M-62,76 Q0,98 62,76 Q50,146 0,148 Q-50,146 -62,76Z" class="mo ln"/><path d="M-54,81 Q0,100 54,81 L50,97 Q0,114 -50,97Z" class="te"/>',sad:'<path d="M-44,118 Q0,74 44,118" class="mk"/>',grit:'<rect x="-52" y="84" width="104" height="46" rx="18" class="te ln"/><path d="M-50,107H50M-26,86V128M0,86V128M26,86V128" class="thin"/>'}[o.mouth||'shock'];
 m+=`<path d="M-250,560 C-262,290 -160,186 0,186 C160,186 262,290 250,560Z" class="hood ln"/>`;
 m+=`<path d="M-128,206 Q0,300 128,206 Q150,160 110,150 L-110,150 Q-150,160 -128,206Z" class="hood2 ln"/><path d="M-44,262V372M44,262V372" class="str"/>`;
 if(ST!='neon')m+=`<rect x="-48" y="120" width="96" height="90" rx="30" class="skin2"/>`;
 m+=`<circle cx="-154" cy="14" r="34" class="skin ln"/><circle cx="154" cy="14" r="34" class="skin ln"/><path d="M-156,-30 C-160,-180 160,-180 156,-30 C160,110 90,178 0,178 C-90,178 -160,110 -156,-30Z" class="skin ln"/>`;
 if(ST=='comic')m+=`<path d="M60,160 C120,130 152,70 152,-20 C160,110 90,178 0,178Z" class="shade"/>`;
 m+=`<path d="${HAIR}" class="hair ln"/>`;
 if(ST!='neon')m+=`<circle cx="-108" cy="76" r="24" class="blush"/><circle cx="108" cy="76" r="24" class="blush"/>`;
 for(const g of[-1,1])m+=`<circle cx="${g*70}" cy="2" r="60" class="lens ln2"/><circle cx="${g*70+e[0]}" cy="${4+e[1]}" r="${o.pu||26}" class="pup"/><circle cx="${g*70+e[0]+9}" cy="${-6+e[1]}" r="8" class="hl"/>`;
 m+=`<path d="M-12,-4 Q0,-14 12,-4" class="ln2 nf"/><ellipse cy="48" rx="24" ry="19" class="nose ln"/>${mouth}`;
 const b=o.brow??0;for(const g of[-1,1])m+=`<path d="M${g*112},${-80+b*14} L${g*34},${-80-b*14}" class="brow"/>`;
 return `<g transform="translate(${x},${y}) scale(${s})">${m}</g>`}
function bot(x,y,s,o={}){let m='';const rL=o.L??-20,rR=o.R??-20;
 for(const k of[-96,-34,34,96])m+=`<rect x="${k-22}" y="100" width="44" height="62" rx="14" class="bot2 ln"/>`;
 m+=`<path d="M0,-116V-168" class="ant"/><circle cy="-184" r="22" class="glow ln"/>`;
 m+=`<g transform="translate(-140,10) rotate(${rL})"><rect x="-76" y="-24" width="92" height="48" rx="20" class="bot2 ln"/></g><g transform="translate(140,10) rotate(${-rR})"><rect x="-16" y="-24" width="92" height="48" rx="20" class="bot2 ln"/></g>`;
 m+=`<rect x="-148" y="-120" width="296" height="240" rx="52" class="bot ln"/>`;
 if(ST=='comic')m+=`<path d="M96,-120 Q148,-118 148,-68 V68 Q148,120 96,120 H-60 Q70,110 92,40 Q112,-30 96,-120Z" class="shade"/>`;
 for(const g of[-1,1])m+=`<rect x="${g*62-22}" y="-56" width="44" height="82" rx="14" class="pup bk"/><circle cx="${g*62+8}" cy="-34" r="9" class="hl"/>`+(ST!='neon'?`<ellipse cx="${g*108}" cy="46" rx="22" ry="15" class="pink"/>`:'')+(o.brow?`<path d="M${g*96},-84 L${g*34},-66" class="brow"/>`:'');
 m+=o.open?'<path d="M-34,34 Q0,46 34,34 Q28,78 0,78 Q-28,78 -34,34Z" class="mo ln"/>':'<path d="M-28,42 Q0,68 28,42" class="mk"/>';
 return `<g transform="translate(${x},${y}) scale(${s}) rotate(${o.r||0})">${m}</g>`}
function bug(x,y,s,o={}){let m='';
 for(const g of[-1,1])for(let k=0;k<3;k++){const Y=-50+k*70;m+=`<path d="M${g*120},${Y} L${g*(215+8*k)},${Y-54+k*34} L${g*(262-6*k)},${Y+34+k*36}" class="leg"/>`}
 m+=`<path d="M-44,-170 Q-70,-270 -130,-276 M44,-170 Q70,-270 130,-276" class="leg"/><circle cx="-132" cy="-276" r="18" class="bg2 ln"/><circle cx="132" cy="-276" r="18" class="bg2 ln"/>`;
 m+=`<ellipse cy="30" rx="168" ry="178" class="bg1 ln"/>`;if(ST=='comic')m+=`<path d="M70,-130 C190,-70 200,120 60,196 C30,206 0,208 -20,207 C110,160 130,0 70,-130Z" class="shade"/>`;
 m+=`<path d="M0,-90V206" class="thin"/>`;for(const[p,r,t]of[[-88,20,30],[88,20,30],[-66,110,24],[66,110,24],[-40,-30,18],[40,-30,18]])m+=`<circle cx="${p}" cy="${r}" r="${t}" class="spot"/>`;
 m+=`<path d="M-112,-96 C-112,-196 112,-196 112,-96 C112,-50 60,-40 0,-40 C-60,-40 -112,-50 -112,-96Z" class="bg2 ln"/>`;
 if(o.ko)for(const g of[-1,1])m+=`<path d="M${g*48-20},-122l40,40m0,-40l-40,40" class="ko"/>`;
 else for(const g of[-1,1])m+=`<circle cx="${g*48}" cy="-106" r="32" class="te ln"/><circle cx="${g*44}" cy="-100" r="13" class="pup"/><path d="M${g*92},-152 L${g*14},-124" class="brow bw"/>`;
 m+=o.ko?'<path d="M-26,-60 q13,-16 26,0 t26,0" class="thin"/>':'<path d="M-40,-66 L-24,-50 L-8,-66 L8,-50 L24,-66 L40,-50" class="tooth"/>';
 return `<g transform="translate(${x},${y}) rotate(${o.r||0}) scale(${s})">${m}</g>`}
const T=(x,y,t,c,o='')=>`<text x="${x}" y="${y}" class="${c}" text-anchor="middle" ${o}>${t}</text>`;
