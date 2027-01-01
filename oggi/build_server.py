# Office · Numeri · «Oggi» a fasce (1/1/2027). Uso: build_server.py src dst (dopo senza-codice)
import sys,json,os
D=os.path.dirname(os.path.abspath(__file__))+'/';sys.path.insert(0,D);import testi as X
s=open(sys.argv[1],newline='',encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
# Corsa su tutto il giorno (e a un'ora passata, per il confronto con ieri): stessa funzione
r("async function lnSnap(env,host,tt,o={}){try{await lnTable(env);await fvLoad(env,tt>0);const now=Date.now(),",open(D+'server.js',encoding='utf8').read()+"async function lnSnap(env,host,tt,o={}){try{await lnTable(env);await fvLoad(env,tt>0);const now=o.at||Date.now(),")
r("WHERE l.host=?1 AND l.ts>=?2 AND l.ts<=?3 AND COALESCE(s.upd,l.ts)>=?4 ORDER BY l.ts DESC LIMIT 200',host,now-216e5,now,from),by=new Map();\n for(const r of S){","WHERE l.host=?1 AND l.ts>=?2 AND l.ts<=?3 AND COALESCE(s.upd,l.ts)>=?4 ORDER BY l.ts DESC LIMIT '+(o.day?3000:200),host,now-(o.day?936e5:216e5),now,o.day?0:from),by=new Map();\n for(const r of S){if(o.day&&r.day!==day)continue;")
r("AND host=?2 AND ts<=?3 ORDER BY ts LIMIT 6000'","AND host=?2 AND ts<=?3 ORDER BY ts LIMIT '+(o.day?60000:6000)")
r("AND ts<=?3 ORDER BY ts LIMIT 4000'","AND ts<=?3 ORDER BY ts LIMIT '+(o.day?40000:4000)")
r("i:z.i,img:z.img,q:z.q,v};out.push(l);","i:z.i,img:z.img,q:z.q,v,...(o.day?{m:LN_P[x.ev.reduce((m,e)=>LN_P[lnStep(e)]>LN_P[m]?lnStep(e):m,'in')],h:x.carts.some(c=>c.c!=='[]')?1:0}:{})};out.push(l);")
r("return {ok:true,at:now,tz:'Europe/Brussels',every:cfg.every,","const an=o.day?((await A('SELECT COUNT(*) n FROM sess WHERE host=?1 AND day=?2 AND ts<=?3 AND id NOT IN (SELECT sid FROM lane WHERE host=?1)',host,day,now))[0]||{}).n||0:0;return {ok:true,at:now,tz:'Europe/Brussels',every:o.day?15000:cfg.every,")
r("anon:Math.max(0,(on[0]?on[0].n:0)-live)","anon:o.day?an:Math.max(0,(on[0]?on[0].n:0)-live)")
r("u.hostname.endsWith('workers.dev')?1:0,{d:b.d}));","u.hostname.endsWith('workers.dev')?1:0,{d:b.d,...(b.day===1?{day:1}:{})}));")
r("if(p==='/api/banco/kpis')return PZJ(await ofKpis(env,h));","if(p==='/api/banco/kpis')return PZJ(await ofKpis(env,h));if(p==='/api/banco/oggi')return PZJ(await ofOggi(env,h,u.hostname.endsWith('workers.dev')?1:0));")
def dentro(k,f):
    global s
    p=s.index('const '+k+'="');q=s.index('\n',p);m=json.loads(s[p+len('const '+k+'='):q].rstrip('\r').rstrip(';'))
    def z(a,b):
        nonlocal m
        assert m.count(a)==1,(k,m.count(a),a[:90]);m=m.replace(a,b)
    m=f(m,z) or m;s=s[:p]+'const '+k+'='+json.dumps(m,ensure_ascii=False)+';'+s[q:]
for k,l in (('OFFICE_JS','it'),('OFFICE_JS_FR','fr')):
    p=s.index('const '+k+'="');q=s.index('\n',p);m=json.loads(s[p+len('const '+k+'='):q].rstrip('\r').rstrip(';'))
    i=m.index("async function loadKpis(){");j=m.index("setInterval(()=>{if(window.OF_V3&&TAB==='dash'&&!document.hidden)loadKpis();},60000);")
    m=m[:i]+open(D+'office.js',encoding='utf8').read().replace('__OG__',json.dumps(X.OG[l],ensure_ascii=False))+m[j:]
    # le fasce non aspettano il resto della Dashboard e restano anche se il resto non si legge
    import re
    m,n=re.subn(r"if\(!silent\)\$\('dash'\)\.innerHTML=['\"](<small>[^'\"]*</small>)['\"];const r=await api\('stats'",lambda g:"if(!silent){$('dash').innerHTML=(window.OF_V3?'<div id=\"kpiTop\"></div>':'')+'"+g[1]+"';if(window.OF_V3)loadKpis();}const r=await api('stats'",m);assert n==1,n
    a="$('dash').innerHTML='<div class=\"res ko\" style=\"display:block\">";n=m.count(a)
    if n!=1:a="$('dash').innerHTML=\"<div class=\\\"res ko\\\" style=\\\"display:block\\\">";n=m.count(a)
    assert n==1,n;m=m.replace(a,a.replace(".innerHTML=",".innerHTML=(window.OF_V3?'<div id=\"kpiTop\"></div>':'')+"))
    i=m.index('async function loadDash(');j=m.index('return;}DS=r;',i);m=m[:j]+"if(window.OF_V3)loadKpis();"+m[j:]
    s=s[:p]+'const '+k+'='+json.dumps(m,ensure_ascii=False)+';'+s[q:]
p=s.index('const CORSA_JS="');q=s.index('\n',p);m=json.loads(s[p+len('const CORSA_JS='):q].rstrip('\r').rstrip(';'))
def z(a,b):
    global m
    assert m.count(a)==1,(m.count(a),a[:90]);m=m.replace(a,b)
z("nd:'non disponibile',","nd:'non disponibile',"+X.CZ['it']);z("nd:'non disponible',","nd:'non disponible',"+X.CZ['fr'])
z("F='all',D=null,","F='all',DAY=0,D=null,")
z("end:function(l){return l.s==='gone'||l.s==='ref';}};","end:function(l){return l.s==='gone'||l.s==='ref';},\n  /* tutto il giorno: gli stessi conti delle fasce di «Oggi» */see:function(l){return l.m>=25;},put:function(l){return l.h||l.m>=35;},left:function(l){return l.q>0&&l.p<95&&(l.s==='gone'||l.s==='risk');},sent:function(l){return l.p>=95;},ref:function(l){return l.s==='ref';}};\n function keys(){return DAY?Object.keys(T.fd):Object.keys(T.f);}")
z("set(FF,Object.keys(IN).map(function(x){","set(DB,DAY?'<button type=\"button\" data-live><b>'+T.day+(F==='ref'?' · '+T.s.ref:'')+'</b><span>'+T.live+' ✕</span></button>':'');DB.hidden=!DAY;\n  set(FF,keys().map(function(x){")
z("+c[x]+'</b>'+T.f[x]+'</button>'","+c[x]+'</b>'+(DAY?T.fd:T.f)[x]+'</button>'")
z("<p class=\"cz-n\" hidden></p></div>'","<p class=\"cz-n\" hidden></p><div class=\"cz-g\" hidden></div></div>'")
z("N=W.children[3];","N=W.children[3],DB=W.children[4];")
z("D&&D.anon?T.anon.replace('{n}',D.anon):''","D&&D.anon?T.anon.replace('{n}',D.anon)+(DAY?T.ndo:''):''")
z("o.get(q?{d:q}:{})","o.get(Object.assign(q?{d:q}:{},DAY?{day:1}:{}))")
z("if(r&&r.ok){okAt=Date.now();D=r;","if(r&&r.ok&&!!DAY===(r.every===15000)){okAt=Date.now();D=r;")
z("if(b.hasAttribute('data-back'))return shut();","if(b.hasAttribute('data-back'))return shut();if(b.hasAttribute('data-live'))return mode(0,'all');")
z(" fit();tick();return {tick:tick,"," function mode(d,f){if(DET)shut();DAY=d;F=f;D=null;rows={};L.innerHTML='';busy=0;tick();}\n fit();tick();return {open:function(f){mode(1,f);},tick:tick,")
z("s>15?T.old","s>(DAY?40:15)?T.old");z("(!okAt||s>15?' ko':'')","(!okAt||s>(DAY?40:15)?' ko':'')")
z("'.cz-l.win{","'.cz-g{order:-1;flex:none}.cz-g button{width:100%;min-height:40px;padding:0 12px;border-radius:12px;border:1.5px solid var(--g);background:#0b2416;display:flex;align-items:center;justify-content:space-between;gap:8px;font-weight:700;font-size:12.5px}.cz-g[hidden]{display:none}'+\n'.cz-l.win{")
s=s[:p]+'const CORSA_JS='+json.dumps(m,ensure_ascii=False)+';'+s[q:]
css=open(D+'office.css',encoding='utf8').read().replace('\n','')
p=s.index('const OFFICE_CSS="');q=s.index('\n',p);m=json.loads(s[p+len('const OFFICE_CSS='):q].rstrip('\r').rstrip(';'));s=s[:p]+'const OFFICE_CSS='+json.dumps(m+'\n'+css,ensure_ascii=False)+';'+s[q:]
open(sys.argv[2],'w',newline='',encoding='utf8').write(s)
