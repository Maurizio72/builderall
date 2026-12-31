# N-23 lato server, sopra N-24. Uso: build_server.py src dst
import sys,json,os
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D);import testi as X
src,dst=sys.argv[1:3];s=open(src,newline='',encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
r("/* ===== ROSSO OFFICE v2 — server ===== */",open(D+'/server.js',encoding='utf8').read()+"/* ===== ROSSO OFFICE v2 — server ===== */")
# la stima di YouFive diventa una funzione sola: la usano il carrello e i punti doppi
r(" const key=test?env.FIVE_SITE_PASS_SECRET_TEST:env.FIVE_SITE_PASS_SECRET,pu=test?env.FIVE_PASS_URL_TEST:(env.FIVE_PASS_URL||"," return SOJ(await soQv(env,test,minor));}\nasync function soQv(env,test,minor){const key=test?env.FIVE_SITE_PASS_SECRET_TEST:env.FIVE_SITE_PASS_SECRET,pu=test?env.FIVE_PASS_URL_TEST:(env.FIVE_PASS_URL||")if s.count("const key=test?env.FIVE_SITE_PASS_SECRET_TEST")else r(" const key=env.FIVE_SITE_PASS_SECRET,pu=env.FIVE_PASS_URL"," return SOJ(await soQv(env,test,minor));}\nasync function soQv(env,test,minor){const key=env.FIVE_SITE_PASS_SECRET,pu=env.FIVE_PASS_URL")
i=s.index("async function soQv(");j=s.index(" return SOJ(v);}",i);q=s[i:j+len(" return SOJ(v);}")]
q2=q.replace("if(!key||!pu)return SOJ({ok:false});","if(!key||!pu)return {ok:false};").replace("return SOJ(hit.v);","return hit.v;").replace(" return SOJ(v);}"," return v;}")
assert 'SOJ' not in q2,q2;s=s.replace(q,q2)
r("if(u.pathname==='/api/order/quote')","if(u.pathname==='/api/order/plus')return pdCart(env,u,ctx);if(u.pathname==='/api/order/quote')")
r("'cart_open','order_submit'].includes(o.y)","'cart_open','order_submit','plus_view','plus_add'].includes(o.y)")
r("if(u.pathname==='/api/banco/soms'){","if(u.pathname==='/api/banco/sopd'){if(role!=='admin')return PZJ({ok:false,reason:'forbidden'},403);return pdOffice(env,u,b);}\nif(u.pathname==='/api/banco/soms'){")
for k,l in (('OFFICE_JS','it'),('OFFICE_JS_FR','fr')):
    p=s.index('const '+k+'="');q=s.index('\n',p);m=json.loads(s[p+len('const '+k+'='):q].rstrip('\r').rstrip(';'))
    def z(a,b):
        global m
        assert m.count(a)==1,(k,m.count(a),a[:90]);m=m.replace(a,b)
    z("async function loadProd(){ms24();","const PD23T="+json.dumps(X.OF[l],ensure_ascii=False)+""";
async function pd23(q){if(ROLE!=='admin')return;let el=$('pd23');if(!el){el=document.createElement('div');el.id='pd23';el.className='card pd23';$('prod').before(el);}const t=PD23T,r=await api('sopd',q||{});if(!r.ok){el.innerHTML='<b>'+t.h+'</b><br><small>'+t.err+'</small>';return;}
 const c=r.top,pt=x=>t.c.replace('{x}',x.x).replace('{e}',eur(x.e)),sold=x=>x.q===0?t.s0:x.q===1?t.s1:t.s.replace('{q}',x.q);
 el.innerHTML='<b>'+t.h+'</b><div class="ms3 p232" role="group">'+[[true,t.on],[false,t.off]].map(([v,x])=>'<button type="button" data-pd="'+(v?1:0)+'" aria-pressed="'+(v===r.on)+'"'+(v&&!r.can?' disabled':'')+'>'+x+'</button>').join('')+'</div><small>'+(r.on?t.x:t.xo)+'</small>'+(!r.can?'<p class="p23l">🔒 '+t.lock+'</p>':r.test?'<p class="p23l">🧪 '+t.pr+'</p>':'')+
 (c?'<div class="p23t"><small>'+t.d+'</small><b>'+esc(c.n)+' · '+eur(c.p)+'</b><span>'+sold(c)+'</span>'+(c.x?'<span>'+pt(c)+'</span>':'')+'<button type="button" class="b bk" data-pn="'+esc(c.id)+'">'+t.no+'</button></div>'+(r.next.length?'<small>'+t.nx+': '+r.next.map(x=>esc(x.n)+' ('+x.q+')').join(' · ')+'</small>':''):'<p>'+t.z+'</p>')+
 (r.no.length?'<div class="p23x"><small>'+t.ex+'</small>'+r.no.map(x=>'<button type="button" class="b bk" data-ps="'+esc(x.id)+'">↺ '+esc(x.n)+'</button>').join('')+'</div>':'')+
 '<div class="mst p23n"><i>'+t.v+'</i><i>'+t.ad+'</i><i>'+t.r+'</i><b>'+r.v+'</b><b>'+r.a+'</b><b>'+(r.v?Math.round(r.a/r.v*100)+' %':'–')+'</b></div><small>'+t.note+'</small>';
 const go=(b,q)=>{if(b.getAttribute('aria-pressed')==='true')return;el.querySelectorAll('button').forEach(x=>x.disabled=true);pd23(q);};
 el.querySelectorAll('[data-pd]').forEach(b=>b.onclick=()=>go(b,{set:b.dataset.pd==='1'}));el.querySelectorAll('[data-pn]').forEach(b=>b.onclick=()=>go(b,{no:b.dataset.pn}));el.querySelectorAll('[data-ps]').forEach(b=>b.onclick=()=>go(b,{si:b.dataset.ps}));}
async function loadProd(){ms24();pd23();""")
    s=s[:p]+'const '+k+'='+json.dumps(m,ensure_ascii=False)+';'+s[q:]
r(".ms3{display:grid;",".p232.ms3{grid-template-columns:1fr 1fr}.ms3 button:disabled{opacity:.45}.p23l{margin:8px 0;padding:9px 11px;border-radius:12px;background:#171c26;border:1px solid #2a3240;font-size:.86rem;line-height:1.35}.p23t{display:grid;gap:4px;margin:10px 0;padding:12px;border-radius:14px;background:#0f131a;border:1.5px solid #ffd60a}.p23t b{font-size:1.1rem}.p23t span{color:#cfd5db;font-size:.9rem}.p23t button,.p23x button{min-height:44px;margin-top:6px}.p23x{display:flex;flex-wrap:wrap;gap:7px;align-items:center;margin:8px 0}.p23x small{width:100%}.p23n.mst{grid-template-columns:1fr 1fr 1fr}.p23n.mst>*{text-align:left}.ms3{display:grid;")
open(dst,'w',newline='',encoding='utf8').write(s)
