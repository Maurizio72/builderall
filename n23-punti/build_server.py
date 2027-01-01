# N-23 lato server, sopra N-24. Uso: build_server.py src dst
import sys,json,os
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D);import testi as X
src,dst=sys.argv[1:3];s=open(src,newline='',encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
r("/* ===== ROSSO OFFICE v2 — server ===== */",open(D+'/server.js',encoding='utf8').read()+"/* ===== ROSSO OFFICE v2 — server ===== */")
# ordine: l'offerta si prende prima di scriverlo; se è finita il cliente lo sa e conferma di nuovo. Chi la prende non partecipa al tiramisù.
r("let win=false;if(elig&&PZ0.first)","const pq=typeof b.plus==='string'?b.plus.slice(0,40):'';let win=false;if(pq){}else if(elig&&PZ0.first)")
r("const gfNo=async reason=>{","if(pq&&!await pdTake(env,test,ctx,pq,id,items,phone,email,typeof b.plusk==='string'?b.plusk.slice(0,40):'')){for(let i=0;rk&&i<3;i++){const x=await env.DB.prepare('SELECT * FROM site_orders WHERE rk=?1 AND test=?2').bind(rk,tt).first();if(x)return again(x);await new Promise(r=>setTimeout(r,250));}/* il perché non si dice: con il telefono di un altro si saprebbe che oggi ha ordinato */return SOJ({ok:false,reason:'plus'});}\n const gfNo=async reason=>{if(pq)await pdDrop(env,id);")
r(" if(!o)return SOJ({ok:false,reason:'net'},503);"," if(pq&&(!o||o.id!==id))await pdDrop(env,id);\n if(!o)return SOJ({ok:false,reason:'net'},503);")
r("const wa=(await env.SITE.get('so_wa'))||SO_WA;","const wa=(await env.SITE.get('so_wa'))||SO_WA,pl=await pdOf(env,test,o.id);")
r("again:rep,prize:{elig:","again:rep,...(pl?{plus:pl}:{}),prize:{elig:!pl&&")
r("if(u.pathname==='/api/order/quote')","if(u.pathname==='/api/order/plus')return pdCart(env,u,ctx);if(u.pathname==='/api/order/quote')")
r("'cart_open','order_submit'].includes(o.y)","'cart_open','order_submit','plus_view','plus_add'].includes(o.y)")
# regalo con un'altra email: l'ordine non parte, il posto si rende
r("if(g.email!==email)return SOJ({ok:false,reason:'giftmail'});","if(g.email!==email){if(pq)await pdDrop(env,id);return SOJ({ok:false,reason:'giftmail'});}")
# il carrello sa subito se c'è la ruota; lo stato del premio arriva dal Pass
r("return SOJ({ok:true,alg:lgAlg(),prize:pz,","return SOJ({ok:true,...(await pdOn(env,!!(u&&u.hostname.endsWith('workers.dev')))?{pd:(await pdBest(env,!!(u&&u.hostname.endsWith('workers.dev')),ctx)).map(a=>a.g)}:{}),alg:lgAlg(),prize:pz,")
r("if(r.ok&&/^(credited|sent|already|none)$/.test(j.status)){","if(r.ok&&/^(credited|sent|already|none)$/.test(j.status)){await pdState(env,o.id,j.offer);")
r("if(r.status==='done')r.pe=ptEnd(r.pass,r.test);","if(r.status==='done'){r.pe=ptEnd(r.pass,r.test);const po=await pdSt(env,r.test,id);if(po)r.po=po;}")
# pagina «Interruttori»: anche i punti doppi, con chi li ha accesi e da quando
r("|soms|chi|","|soms|sopd|chi|")
r("T(async()=>({tira:b(await pzLive(env,!!tt))})),","T(async()=>({tira:b(await pzLive(env,!!tt))})),T(async()=>({pd:b(await pdOn(env,!!tt))})),")
r("if(u.pathname==='/api/banco/soms'){","if(u.pathname==='/api/banco/sopd'){if(role!=='admin')return PZJ({ok:false,reason:'forbidden'},403);return pdOffice(env,u,b);}\nif(u.pathname==='/api/banco/soms'){")
for k,l in (('OFFICE_JS','it'),('OFFICE_JS_FR','fr')):
    p=s.index('const '+k+'="');q=s.index('\n',p);m=json.loads(s[p+len('const '+k+'='):q].rstrip('\r').rstrip(';'))
    def z(a,b):
        global m
        assert m.count(a)==1,(k,m.count(a),a[:90]);m=m.replace(a,b)
    z("async function loadProd(){ms24();","const PD23T="+json.dumps(X.OF[l],ensure_ascii=False)+""";
async function pd23(q){if(ROLE!=='admin')return;let el=$('pd23');if(!el){el=document.createElement('div');el.id='pd23';el.className='card pd23';$('prod').before(el);}const t=PD23T,r=await api('sopd',q||{});if(!r.ok){el.innerHTML='<b>'+t.h+'</b><br><small>'+t.err+'</small>';return;}
 const c=r.top,tetto=r.cap*Math.max(c?c.p:0,...(r.grp||[]).map(a=>a.x/100)),pt=x=>t.c.replace('{x}',x.x).replace('{e}',eur(x.x/100)),sold=x=>x.q===0?t.s0:x.q===1?t.s1:t.s.replace('{q}',x.q);
 el.innerHTML='<b>'+t.h+'</b><div class="ms3 p232" role="group">'+[[true,t.on],[false,t.off]].map(([v,x])=>'<button type="button" data-pd="'+(v?1:0)+'" aria-pressed="'+(v===r.on)+'"'+(v&&!r.can?' disabled':'')+'>'+x+'</button>').join('')+'</div><small>'+(r.on?t.x:t.xo)+'</small>'+(!r.can?'<p class="p23l">🔒 '+t.lock+'</p>':r.test?'<p class="p23l">🧪 '+t.pr+'</p>':'')+
 (r.five?'<p class="p23l">'+t.y.replace('{l}',r.left)+'</p>':'<div class="p23c"><button type="button" class="b bk" data-pc="'+(r.cap-1)+'"'+(r.cap<2?' disabled':'')+' aria-label="−1">−</button><span><b>'+t.cap.replace('{n}',r.cap)+'</b><small>'+t.used.replace('{u}',r.used).replace('{n}',r.cap)+'</small></span><button type="button" class="b bk" data-pc="'+(r.cap+1)+'"'+(r.cap>=r.max?' disabled':'')+' aria-label="+1">+</button></div>')+(c&&!r.five?'<p class="p23l">'+t.cost.replace('{d}',eur(tetto)).replace('{m}',eur(tetto*30))+'</p>':'')+(r.five?'':'<div class="p23w"><b>🎡 '+t.ch+'</b><small>'+(r.mine.length>1?t.chn:r.mine.length?t.ch1:t.ch0)+'</small>'+(r.mine.length?'<div class="p23x">'+r.mine.map(x=>'<button type="button" class="b bk on" data-pw="'+esc(x.id)+'">✕ '+esc(x.n)+(x.off?' ⏸':'')+'</button>').join('')+'</div>':'')+'<small>'+(r.mine.length>6?t.chm:t.chp)+'</small>'+(r.mine.length>6?'':'<div class="p23r">'+r.cat.map(x=>'<button type="button" class="b bk" data-pz="'+esc(x.id)+'">＋ '+esc(x.n)+'<i>'+eur(x.p*r.cap)+'</i></button>').join('')+'</div>')+'</div>')+(r.grp&&r.grp.length?'<div class="p23w"><b>🛒 '+t.gh+'</b><small>'+t.gs+'</small>'+r.grp.map(a=>'<div class="p23g"><span>'+a.c.map(k=>esc(t.gc[k]||k)).join(' / ')+'</span><b>'+esc(a.n)+'</b></div>').join('')+'</div>':'')+(c?'<div class="p23t"><small>'+t.d+'</small><b>'+esc(c.n)+' · '+eur(c.p)+'</b>'+(r.five?'':'<span>'+(r.mine.length?t.d1:sold(c))+'</span>')+(c.x?'<span>'+pt(c)+'</span>':'')+(r.five||r.mine.length?'':'<button type="button" class="b bk" data-pn="'+esc(c.id)+'">'+t.no+'</button>')+'</div>'+(r.next.length?'<small>'+t.nx+': '+r.next.map(x=>esc(x.n)+(r.five||r.mine.length?'':' ('+x.q+')')).join(' · ')+'</small>':''):'<p>'+t.z+'</p>')+
 (r.no.length&&!r.five&&!r.mine.length?'<div class="p23x"><small>'+t.ex+'</small>'+r.no.map(x=>'<button type="button" class="b bk" data-ps="'+esc(x.id)+'">↺ '+esc(x.n)+'</button>').join('')+'</div>':'')+
 '<div class="mst p23n"><i>'+t.v+'</i><i>'+t.ad+'</i><i>'+t.r+'</i><b>'+r.v+'</b><b>'+r.a+'</b><b>'+(r.v?Math.round(r.a/r.v*100)+' %':'–')+'</b></div><small>'+t.note+'</small>';
 const go=(b,q)=>{if(b.getAttribute('aria-pressed')==='true')return;el.querySelectorAll('button').forEach(x=>x.disabled=true);pd23(q);};
 el.querySelectorAll('[data-pd]').forEach(b=>b.onclick=()=>go(b,{set:b.dataset.pd==='1'}));el.querySelectorAll('[data-pc]').forEach(b=>b.onclick=()=>go(b,{cap:+b.dataset.pc}));el.querySelectorAll('[data-pz]').forEach(b=>b.onclick=()=>go(b,{ok:b.dataset.pz}));el.querySelectorAll('[data-pw]').forEach(b=>b.onclick=()=>go(b,{ko:b.dataset.pw}));el.querySelectorAll('[data-pn]').forEach(b=>b.onclick=()=>go(b,{no:b.dataset.pn}));el.querySelectorAll('[data-ps]').forEach(b=>b.onclick=()=>go(b,{si:b.dataset.ps}));}
async function loadProd(){ms24();pd23();""")
    z('["menu", "tira"]','["menu", "pd", "tira"]');z(X.SWM[l],X.SWM[l]+', "pd": "'+X.OF[l]['h'][2:]+'"')
    s=s[:p]+'const '+k+'='+json.dumps(m,ensure_ascii=False)+';'+s[q:]
r(".ms3{display:grid;",".p232.ms3{grid-template-columns:1fr 1fr}.ms3 button:disabled{opacity:.45}.p23l{margin:8px 0;padding:9px 11px;border-radius:12px;background:#171c26;border:1px solid #2a3240;font-size:.86rem;line-height:1.35}.p23t{display:grid;gap:4px;margin:10px 0;padding:12px;border-radius:14px;background:#0f131a;border:1.5px solid #ffd60a}.p23t b{font-size:1.1rem}.p23t span{color:#cfd5db;font-size:.9rem}.p23t button,.p23x button{min-height:44px;margin-top:6px}.p23x{display:flex;flex-wrap:wrap;gap:7px;align-items:center;margin:8px 0}.p23x small{width:100%}.p23w{display:grid;gap:6px;margin:10px 0;padding:12px;border-radius:14px;background:#171c26;border:1px solid #2a3240;min-width:0}.p23w .p23x{margin:0}.p23w .on{border-color:#ffd60a;color:#ffd60a}.p23r{display:flex;gap:7px;overflow-x:auto;padding-bottom:6px}.p23r button{flex:none;min-height:48px;display:grid;gap:2px;justify-items:start;margin:0;white-space:nowrap}.p23r i{font-style:normal;font-size:.74rem;color:#9aa4b0}.p23n.mst{grid-template-columns:1fr 1fr 1fr}.p23g{display:grid;grid-template-columns:1fr 1.4fr;gap:8px;align-items:center;padding:8px 10px;border-radius:10px;background:#0f131a}.p23g span{color:#9aa4b0;font-size:.86rem}.p23c{display:grid;grid-template-columns:52px 1fr 52px;gap:8px;align-items:center;margin:10px 0;text-align:center}.p23c button{min-height:52px;font-size:1.5rem;margin:0}.p23c b{display:block;font-size:1.25rem}.p23n.mst>*{text-align:left}.ms3{display:grid;")
open(dst,'w',newline='',encoding='utf8').write(s)
