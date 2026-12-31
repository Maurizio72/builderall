# N-23 lato pagina cliente, sopra N-24. Uso: build_client.py src dst
import sys,json,os
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D);import testi as X
s=open(sys.argv[1],newline='',encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
r("function smartSug(ids){","""/* N-23 (31/12/2026) «Prendi anche questo: punti doppi». Prodotto, punti e acceso/spento li dice il server; qui si mostra e basta. Spenta: resta il suggerimento di prima. */
var PDT="""+json.dumps(X.PD,ensure_ascii=False)+""",PD={t:0,b:0,on:false,l:[]},PDS='';try{PDS=sessionStorage.getItem('rosso_pd')||'';}catch(_){}
function pdT(){return PDT[L()]||PDT.fr;}
function pdLoad(){if(TM||TAV||PD.b||Date.now()-PD.t<600000)return;PD.b=1;fetch('/api/order/plus',{cache:'no-store'}).then(function(r){return r.json();}).then(function(j){PD.on=!!(j&&j.ok&&j.on);PD.l=PD.on&&Array.isArray(j.l)?j.l:[];}).catch(function(){PD.on=false;PD.l=[];}).then(function(){PD.b=0;PD.t=Date.now();if(PD.on&&CUR==='carrello'&&CS==='cart')renderCart();});}
/* Uno solo: quello preso (si conferma lì), altrimenti il primo che non è già nel carrello. */
function pdPick(){var a=PD.l.filter(function(x){return cItem(x.id);}),mine=PDS&&CART[PDS]?a.filter(function(x){return x.id===PDS;})[0]:null;return mine?{x:mine,got:true}:{x:a.filter(function(x){return !CART[x.id];})[0]};}
function pdRow(){var k=pdPick(),x=k.x;if(!x)return '';var c=cItem(x.id),t=pdT(),p=prodOf(x.id),f=function(m){return esc(m).replace('{n}','<span translate="no">'+esc(c.n)+'</span>').replace('{x}',rtN(x.x)).replace('{e}',eur(x.e)+'\u00a0€');};var ti=x.m>2?t.tn.replace('{m}',x.m):t.t;if(!k.got)setTimeout(function(){fun('plus_view',x.id);},0);
 return '<div class="v3pd'+(k.got?' got':'')+(PD.seen?'':' new')+'" role="group" aria-label="'+esc(ti)+'">'+(p&&p.top?'<img src="'+(p.mini||p.top)+'" alt="">':'<i aria-hidden="true">⭐</i>')+'<div><b>'+(k.got?'✓ ':'')+esc(ti)+'</b>'+(k.got?'<span role="status">'+f(t.k)+'</span>':'<span>'+f(t.a)+' · '+eur(c.p)+'\u00a0€</span><em>'+f(t.g)+'</em>')+'</div><button type="button" data-pd="'+x.id+'"'+(k.got?' data-u="1"':'')+'>'+esc(k.got?t.u:t.b)+'</button></div>';}
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('#v3cart [data-pd]');if(!b)return;var id=b.getAttribute('data-pd'),u=b.getAttribute('data-u');PDS=u?'':id;try{PDS?sessionStorage.setItem('rosso_pd',PDS):sessionStorage.removeItem('rosso_pd');}catch(_){}cAdd(id,u?-1:1);if(u)sPop();else{sCrystal();fun('plus_add',id);}vib(12);renderCart();});
function smartSug(ids){""")
r("(sug.length?'<div class=\"v3sug v3s1\">","(PD.on&&!TM&&!TAV?pdRow():sug.length?'<div class=\"v3sug v3s1\">")
r("cpPaint();cpLoad();g2Paint();","if(CS==='cart'){pdLoad();if($3('v3cart')&&$3('v3cart').querySelector('.v3pd'))setTimeout(function(){PD.seen=1;},900);}cpPaint();cpLoad();g2Paint();")
css=""".v3pd{display:grid;grid-template-columns:46px 1fr auto;gap:10px;align-items:center;padding:8px 10px;border-radius:14px;background:#ffd60a;color:#0b0d10}.v3pd img{width:46px;height:46px;object-fit:contain}.v3pd i{font-style:normal;font-size:1.7rem;text-align:center}.v3pd div{min-width:0;text-align:left;display:grid;gap:2px}.v3pd b{font:900 1rem/1.1 Inter,system-ui,sans-serif;text-transform:uppercase;letter-spacing:.01em}.v3pd span{font:700 .84rem/1.2 Inter,system-ui,sans-serif}.v3pd div>span span{font:inherit}.v3pd em{font:700 .8rem/1.2 Inter,system-ui,sans-serif;font-style:normal}.v3pd button{min-height:48px;padding:0 13px;border:0;border-radius:12px;background:#0b0d10;color:#ffd60a;font:800 .9rem/1 Inter,system-ui,sans-serif;cursor:pointer}.v3pd button:focus-visible{outline:3px solid #0b0d10;outline-offset:2px}.v3pd.got button{background:transparent;color:#0b0d10;box-shadow:inset 0 0 0 1.5px #0b0d10}.v3pd.new{animation:v3pdl .8s ease-out 1}@keyframes v3pdl{0%{opacity:0;transform:scale(.97)}35%{opacity:1;box-shadow:0 0 0 6px rgba(255,214,10,.5)}100%{box-shadow:0 0 0 0 rgba(255,214,10,0)}}@media(prefers-reduced-motion:reduce){.v3pd.new{animation:none}}@media(max-width:340px){.v3pd{grid-template-columns:1fr auto}.v3pd img,.v3pd i{display:none}}"""
r('var CSS_STAGE="','var CSS_STAGE="'+css)
open(sys.argv[2],'w',newline='',encoding='utf8').write(s)
