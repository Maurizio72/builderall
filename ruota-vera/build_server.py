# La ruota per il SITO VERO. Parte dal server vero in linea (wk341, 0e9703434eb9). Uso: build_server.py src dst. Dentro: n23-punti + il collegamento a YouFive. Fuori: punti senza codice, Office a fasce, U-2.
import sys,os,json,subprocess,tempfile
D=os.path.dirname(os.path.abspath(__file__));src,dst=sys.argv[1:3]
import importlib.util as iu;sp=iu.spec_from_file_location('tv',D+'/testi.py');X=iu.module_from_spec(sp);sp.loader.exec_module(X)
t=tempfile.mktemp('.js');subprocess.run([sys.executable,D+'/../n23-punti/build_server.py',src,t],check=True);s=open(t,newline='',encoding='utf8').read();os.remove(t)
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
def taglia(a,z,b):
    global s
    assert s.count(a)==1,(s.count(a),a);i=s.index(a);j=s.index(z,i);s=s[:i]+b+s[j:]
r('const PD_LIVE=false,','const PD_LIVE=true,')
taglia('   PD_LIVE resta falso finché','const PD_LIVE','   Sul sito vero la ruota esce solo quando YouFive manda l’offerta: vedi pdOn. ===== */\n')
taglia("/* Senza il segreto del server niente offerta","/* La classifica del giorno",open(D+'/server.js',encoding='utf8').read())
# sul sito vero conta solo YouFive: se fra la domanda e l'ordine smette di parlare, nessuna promessa
r("if(pdFive())return pdHold(env,test,l,c,oid,items,phone,email);const day=pzDay(Date.now()),who","if(!pdFive())return null;return pdHold(env,test,l,c,oid,items,phone,email);const day=pzDay(Date.now()),who")
i=s.index("return pdHold(env,test,l,c,oid,items,phone,email);const day=");i+=len("return pdHold(env,test,l,c,oid,items,phone,email);");j=s.index("/* Con YouFive: il posto si chiede",i);s=s[:i]+"}\n"+s[j:]
taglia('async function pdOffice(env,u,b,ctx){','/* «Sono arrivati» lo dice solo YouFive',open(D+'/office.js',encoding='utf8').read())
r('return pdOffice(env,u,b);}','return pdOffice(env,u,b,null,req);}')
r(".bind(oid,o.state).run()",".bind(oid,o.state==='closed'&&o.full===true?'full':o.state).run()")
for k,l in (('OFFICE_JS','it'),('OFFICE_JS_FR','fr')):
    p=s.index('const '+k+'="');q=s.index('\n',p);m=json.loads(s[p+len('const '+k+'='):q].rstrip('\r').rstrip(';'))
    def z(a,b,n=1):
        global m
        assert m.count(a)==n,(k,m.count(a),a[:90]);m=m.replace(a,b)
    z('async function pd23(q){','const PDVT='+json.dumps(X.OF[l],ensure_ascii=False)+';let PDVE=\'\';\nasync function pd23(q){')
    z("r=await api('sopd',q||{});if(!r.ok){","V=PDVT;let r=await api('sopd',q||{});PDVE='';if(!r.ok&&q){PDVE=V.lk[r.reason]||V.lk.net;r=await api('sopd',{});}if(!r.ok){")
    z(" const c=r.top,tetto="," if(r.lk){el.innerHTML='<b>'+t.h+'</b><p class=\"p23l\">🔒 '+(V.lk[r.lk]||V.lk.net)+'</p>'+(r.lk==='in'?'<button type=\"button\" class=\"b\" data-pv=\"in\">👤 '+V.go+'</button>':'');const g=el.querySelector('[data-pv]');if(g)g.onclick=()=>{const p=DKG.find(x=>x[0]==='pren')[4][0];pgGo(p);};return;}\n const c=r.top,tetto=")
    z("(!r.can?'<p class=\"p23l\">🔒 '+t.lock+'</p>':r.test?'<p class=\"p23l\">🧪 '+t.pr+'</p>':'')+","(PDVE?'<p class=\"p23l p23e\" role=\"alert\">⚠ '+PDVE+'</p>':'')+'<div class=\"p23a\" hidden><p class=\"p23l\">'+V.ag+'</p><div class=\"ms3 p232\"><button type=\"button\" class=\"p23y\" data-pa=\"1\">'+V.ay+'</button><button type=\"button\" data-pa=\"0\">'+V.an+'</button></div></div>'+(r.low?'<p class=\"p23l\">⚠ '+V.low+'</p>':'')+(r.mg||[]).map(g=>'<p class=\"p23l\">⚠ '+V.mg.replace('{g}',esc(t.gc[g]||g))+'</p>').join('')+")
    z("(r.mine.length>1?t.chn:r.mine.length?t.ch1:t.ch0)+'</small>'","(r.mine.length>1?t.chn:r.mine.length?t.ch1:t.ch0)+(r.mine.length>3?' '+V.ro:'')+(r.on?' '+V.to:'')+'</small>'")
    z("+'</b></div><small>'+t.note+'</small>';","+'</b></div><small>'+V.mo.replace('{n}',r.mo.n).replace('{x}',r.mo.x).replace('{w}',r.mo.w)+'</small><br><small>'+V.ve+'</small><br><small>'+t.note+'</small>';")
    z("el.querySelectorAll('[data-pd]').forEach(b=>b.onclick=()=>go(b,{set:b.dataset.pd==='1'}));","el.querySelectorAll('[data-pd]').forEach(b=>b.onclick=()=>{if(b.dataset.pd==='1'&&!r.on){const a=el.querySelector('.p23a');a.hidden=false;a.scrollIntoView({block:'center'});return;}go(b,{set:false});});el.querySelectorAll('[data-pa]').forEach(b=>b.onclick=()=>{if(b.dataset.pa==='1')go(b,{set:true,agree:true});else el.querySelector('.p23a').hidden=true;});")
    z("'</b><small>'+t.gs+'</small>'","'</b><small>'+V.gs+'</small>'")
    s=s[:p]+'const '+k+'='+json.dumps(m,ensure_ascii=False)+';'+s[q:]
r(".p23t{display:grid;gap:4px;",".p23e{border-color:#ff5a62}.p23a{padding:10px;border-radius:14px;border:1.5px solid #2ee59d;box-shadow:0 0 14px -4px #2ee59d}.p23y{background:linear-gradient(#35cf7e,#16a34a 55%,#0e7434)!important;color:#fff!important;border-color:#8dffc2!important}.p23t{display:grid;gap:4px;")
r("border:1.5px solid #ffd60a}.p23t b","border:1.5px solid #22d3ee}.p23t b");r(".p23w .on{border-color:#ffd60a;color:#ffd60a}",".p23w .on{border-color:#8dffc2;color:#fff;background:#12402a}") # mai oro
assert 'LK_LIVE' not in s and '/api/banco/oggi' not in s
open(dst,'w',newline='',encoding='utf8').write(s)
