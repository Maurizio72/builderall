# N-21 lato server. Uso: build_server.py src dst  (wk327t per la prova; vale anche per wk327)
import sys,json,os
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D);import testi as X
src,dst=sys.argv[1:3];s=open(src,newline='',encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
j=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'));J=lambda x:json.dumps(x,ensure_ascii=False)[1:-1]
def o(a,b,n=2): r(J(a),J(b),n)
v=open(D+'/server.js',encoding='utf8').read()
for k,x in (('UI',X.UI),('DOC',X.DOC),('AL',X.AL),('AN',X.AN),('OP',X.OP),('PVA',X.PVA)): v=v.replace('__'+k+'__',j(x))
r("/* ===== ROSSO OFFICE v2 — server ===== */",v+"/* ===== ROSSO OFFICE v2 — server ===== */")
r("async function route(req,env,ctx){","async function route(req,env,ctx){return lgPut(new URL(req.url),await route0(req,env,ctx));}\nasync function route0(req,env,ctx){")
r("if(u.pathname==='/regolamento-tiramisu')return","if(u.pathname.startsWith('/info/')&&!OFH)return lgPage(env,u,ctx,test);if(u.pathname==='/api/opinione'&&!OFH)return opSend(req,env,test);if(u.pathname==='/regolamento-tiramisu')return")
r("if(u.pathname==='/api/banco/soclients'||","if(u.pathname==='/api/banco/soop'){if(role!=='admin')return PZJ({ok:false,reason:'forbidden'},403);return opOffice(env,b,u.hostname.endsWith('workers.dev')?1:0);}\nif(u.pathname==='/api/banco/soclients'||")
r("return SOJ({ok:true,prize:pz,meteo:await soMeteo(env),","return SOJ({ok:true,alg:lgAlg(),prize:pz,meteo:await soMeteo(env),")
# --- cookie: y tutto · n niente · s solo visite di ROSSO · g solo Google e Meta. get() resta «y/n» e parla della misura di ROSSO; raw() è la scelta intera.
r("v[0]==='y'&&Date.now()-(+v[1]||0)<15552e6;}catch(e){return false;}}\"","(v[0]==='y'||v[0]==='s')&&Date.now()-(+v[1]||0)<15552e6;}catch(e){return false;}}\"")
o("function get(){try{var v=(localStorage.getItem('rosso_ck')||'').split(':');if((v[0]==='y'||v[0]==='n')&&","function get(){var v=raw();return v==='s'?'y':v==='g'?'n':v;}\nfunction raw(){try{var v=(localStorage.getItem('rosso_ck')||'').split(':');if(/^[ynsg]$/.test(v[0])&&",1)
o("if(v==='y')load();else{wipe();if(on)location.reload();}}\nif(get()==='y')load();else wipe();return {get:get,set:set};","if(v==='y'||v==='g')load();else{wipe();if(on)location.reload();}}\nif(raw()==='y'||raw()==='g')load();else wipe();return {get:get,raw:raw,set:set};",1)
i=s.index("function ckBox(l){");e=s.index("\n",i)
s=s[:i]+"const CKS="+j(X.CK)+""";
function ckBox(l){const t=CKT[l]||CKT.fr,z=CKS[l]||CKS.fr,B='flex:1;min-height:46px;border-radius:12px;border:1px solid #2a3240;background:#171c26;color:#fff;font:700 1rem Inter,sans-serif;cursor:pointer',R=(k,a,b)=>'<button type="button" role="switch" data-cks="'+k+'" aria-checked="false" style="display:flex;width:100%;align-items:center;gap:12px;text-align:left;margin-top:8px;padding:9px 12px;min-height:56px;border-radius:12px;border:1px solid #2a3240;background:#171c26;color:#fff;font:400 .92rem/1.35 Inter,sans-serif;cursor:pointer"><span style="flex:1"><b>'+a+'</b><br>'+b+'</span><i style="font:800 1.2rem Inter;font-style:normal"></i></button>';
 return '<div id="cookies" style="max-width:460px;margin:18px 0;padding:16px;border-radius:16px;border:1px solid #2a3240;background:#0f131a;color:#fff"><b>🍪 '+t[0]+'</b><p style="margin:6px 0 12px;color:#cfd5db" aria-live="polite">'+t[1]+'<b id="ckS"></b></p><div style="display:flex;gap:10px"><button type="button" data-ckv="n" style="'+B+'">'+t[5]+'</button><button type="button" data-ckv="y" style="'+B+'">'+t[6]+'</button></div><p style="margin:16px 0 0"><b>'+z.h+'</b></p>'+R('s',z.o,z.od)+R('g',z.g,z.gd)+'<button type="button" id="ckG" style="'+B+';width:100%;margin-top:10px">'+z.v+'</button></div><script>'+HEADCK.replace('__GID__','')+'(function(){var T='+JSON.stringify(z.st)+',W=document.querySelectorAll("[data-cks]");function p(b,v){b.setAttribute("aria-checked",v);b.lastChild.textContent=v?"✓":"✕";b.lastChild.style.color=v?"#2ee59d":"#aab2be";b.style.borderColor=v?"#2ee59d":"#2a3240";}function s(){var g=rossoCk.raw();document.getElementById("ckS").textContent=T[g==="y"?0:g==="n"?1:g?2:3];document.querySelectorAll("[data-ckv]").forEach(function(b){b.style.borderColor=b.getAttribute("data-ckv")===g?"#22d3ee":"#2a3240";});W.forEach(function(b){p(b,g==="y"||g===b.getAttribute("data-cks"));});}s();W.forEach(function(b){b.onclick=function(){p(b,b.getAttribute("aria-checked")!=="true");};});document.getElementById("ckG").onclick=function(){var a=[].map.call(W,function(b){return b.getAttribute("aria-checked")==="true";});rossoCk.set(a[0]&&a[1]?"y":a[0]?"s":a[1]?"g":"n");s();};document.querySelectorAll("[data-ckv]").forEach(function(b){b.onclick=function(){rossoCk.set(b.getAttribute("data-ckv"));s();};});})();</script>';}"""+s[e:]
# --- Office: Clienti → Opinioni (titolare)
for k,l in (('OFFICE_JS','it'),('OFFICE_JS_FR','fr')):
    p=s.index('const '+k+'="');q=s.index('\n',p);m=json.loads(s[p+len('const '+k+'='):q].rstrip('\r').rstrip(';'));T=X.OFF[l]
    def z(a,b):
        global m
        assert m.count(a)==1,(k,m.count(a),a[:90]);m=m.replace(a,b)
    a='</button></div><div id="clV"></div>\';document.querySelectorAll(\'[data-cv]\')';z(a,'</button><button type="button" data-cv="o" id="clO">'+T['t']+'</button></div><div id="clV"></div>\';document.querySelectorAll(\'[data-cv]\')')
    z("if(CL.v==='r')return loadRem();","if(CL.v==='o')return loadOp();if(CL.v==='r')return loadRem();")
    z("function clAgo(d){","const OPT="+j(T)+""";
async function loadOp(q){const el=$('clV');if(!el)return;if(!el.innerHTML)el.innerHTML='<div class="card"><small>'+OPT.load+'</small></div>';const r=await api('soop',q||{});if(CL.v!=='o')return;if(!r.ok){el.innerHTML='<div class="card"><small>'+OPT.err+'</small></div>';return;}
 const n=r.rows.filter(x=>!x.seen).length;if($('clO'))$('clO').textContent=n?OPT.tw.replace('{n}',n):OPT.t;
 el.innerHTML=r.rows.length?r.rows.map(x=>{const c=String(x.contact||''),m=/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(c),t=!m&&/^[+\\d][\\d\\s./-]{7,}$/.test(c);return '<div class="card op'+(x.seen?' v':'')+'"><b>'+esc(OPT.k[x.kind]||x.kind)+'</b> <small>'+dt(x.ts)+' · '+esc(x.lang).toUpperCase()+(x.seen?' · '+OPT.seen:'')+'</small><p>'+esc(x.txt)+'</p>'+(c&&!m&&!t?'<p><small>'+esc(c)+'</small></p>':'')+'<div class="os-a">'+(t?'<a class="b bk" href="tel:'+esc(c.replace(/[^+\\d]/g,''))+'">'+OPT.tel+'</a>':'')+(m?'<a class="b bk" href="mailto:'+esc(c)+'">'+OPT.mail+'</a>':'')+'<button type="button" class="b '+(x.seen?'bk':'bg')+'" data-ops="'+esc(x.id)+'" data-on="'+(x.seen?'':'1')+'">'+(x.seen?OPT.re:OPT.done)+'</button></div></div>';}).join(''):'<div class="tk-0" style="padding-top:12vh">'+OPT.none+'</div>';
 el.querySelectorAll('[data-ops]').forEach(b=>b.onclick=()=>{b.disabled=true;loadOp({op:'seen',id:b.dataset.ops,on:!!b.dataset.on});});}
function clAgo(d){""")
    s=s[:p]+'const '+k+'='+json.dumps(m,ensure_ascii=False)+';'+s[q:]
r(".cl-t{display:grid;grid-template-columns:1fr 1fr;gap:8px;",".op p{margin:8px 0;white-space:pre-wrap;overflow-wrap:anywhere}.op.v{opacity:.72}.op a.b{display:flex;align-items:center;justify-content:center;text-decoration:none}.cl-t{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;")
open(dst,'w',newline='',encoding='utf8').write(s)
