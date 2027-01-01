# N-23 lato pagina cliente, sopra N-24. Uso: build_client.py src dst
import sys,json,os
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D);import testi as X
s=open(sys.argv[1],newline='',encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
r("function smartSug(ids){","""/* N-23 (31/12/2026) Offerta del momento. Prodotto, punti, quante ne restano e acceso/spento li dice il server; i prodotti scorrono e si fermano sempre su quello deciso, uguale per tutti. Spenta: resta il suggerimento di prima. */
var PDT="""+json.dumps(X.PD,ensure_ascii=False)+""",PD={t:0,b:0,on:false,l:[],left:0,tira:false,go:0},PDS='',PDM=2000,PDN=false;try{PDN=!!sessionStorage.getItem('rosso_pdn');PDS=sessionStorage.getItem('rosso_pd')||'';if(sessionStorage.getItem('rosso_pdv'))PD.go=1;}catch(_){}
function pdT(){return PDT[L()]||PDT.fr;}
function pdF(m,n,x){return esc(m).replace('{n}','<span translate="no">'+esc(n)+'</span>').replace('{x}',rtN(x)).replace('{e}',eur(x/100)+'\\u00a0€');}
function pdSet(id){PDS=id;try{id?sessionStorage.setItem('rosso_pd',id):sessionStorage.removeItem('rosso_pd');}catch(_){}}
function pdLoad(){if(TM||TAV||PD.b||Date.now()-PD.t<60000)return;PD.b=1;var h=JSON.stringify([PD.on,PD.l,PD.left,PD.tira]);fetch('/api/order/plus',{cache:'no-store'}).then(function(r){return r.json();}).then(function(j){PD.on=!!(j&&j.ok&&j.on);PD.l=PD.on&&Array.isArray(j.l)?j.l:[];PD.left=PDN?0:+(j&&j.left)||0;PD.tira=!!(j&&j.t);}).catch(function(){PD.on=false;PD.l=[];}).then(function(){PD.b=0;PD.t=Date.now();if(h!==JSON.stringify([PD.on,PD.l,PD.left,PD.tira])&&CUR==='carrello'&&CS==='cart')renderCart();});}
/* Uno solo: quello preso (si conferma lì), altrimenti il primo che non è già nel carrello. */
function pdPick(){var a=PD.l.filter(function(x){return cItem(x.id);}),mine=PDS&&CART[PDS]&&PD.left?a.filter(function(x){return x.id===PDS;})[0]:null;return mine?{x:mine,got:true}:{x:a.filter(function(x){return !CART[x.id];})[0]};}
/* Cosa si manda con l'ordine: solo l'offerta presa con il suo tasto e ancora nel carrello. */
function pdOrd(){var k=PD.on&&!TM&&!TAV?pdPick():{};return k.got?k.x.id:undefined;}
function pdImg(p){return p&&(p.mini||p.top)||'';}
/* Il rullo: otto prodotti veri del menu e in fondo quello di oggi. Il ritardo negativo lo tiene al punto giusto anche se la pagina si ridisegna mentre scorre. */
function pdReel(id){var end=prodOf(id),e=pdImg(end),a=(window.MENU&&MENU.products||[]).filter(function(p){return pdImg(p)&&p.id!==id;}),n=Math.min(8,a.length),st=Math.max(1,Math.floor(a.length/Math.max(1,n))),l=[],i;if(!e)return '<i aria-hidden="true">⭐</i>';for(i=0;i<n;i++)l.push(pdImg(a[i*st]));l.push(e);
 var run=PD.go>1?Date.now()-PD.go:PDM;if(run>=PDM)return '<span class="rl" aria-hidden="true"><img src="'+e+'" alt=""></span>';return '<span class="rl" aria-hidden="true"><u style="--n:'+(l.length-1)+';animation-delay:-'+run+'ms">'+l.map(function(x){return '<img src="'+x+'" alt="">';}).join('')+'</u></span>';}
function pdRow(){var k=pdPick(),x=k.x;if(!x)return '';var c=cItem(x.id),t=pdT(),pr=PD.left>0,run;
 if(!k.got&&!PD.go){PD.go=matchMedia('(prefers-reduced-motion: reduce)').matches?1:Date.now();try{sessionStorage.setItem('rosso_pdv','1');}catch(_){}}
 if(k.got)PD.go=1;run=PD.go>1?Date.now()-PD.go:PDM;if(run<PDM)setTimeout(function(){if(PD.go>1&&Date.now()-PD.go>=PDM-20){PD.go=1;var e=document.querySelector('#v3cart .v3pd.run');if(e)e.classList.remove('run');}},PDM-run+30);
 if(!k.got)setTimeout(function(){fun('plus_view',x.id);},0);
 return '<div class="v3pd'+(k.got?' got':'')+(run<PDM?' run':'')+'" role="group" aria-label="'+esc(pr?t.t:t.t0)+'">'+pdReel(x.id)+'<div><b>'+(k.got?'✓ ':'')+esc(pr?t.t:t.t0)+'</b>'+(k.got?'<span role="status">'+pdF(t.k,c.n,x.x)+'</span>'+(PD.tira?'<small>'+esc(t.w)+'</small>':''):'<span>'+pdF(t.a,c.n,0)+' · '+eur(c.p)+'\\u00a0€</span>'+(pr?'<em>'+pdF(t.g,c.n,x.x)+'</em><small>'+esc((PD.left===1?t.r1:t.r).replace('{r}',PD.left))+' · '+esc(t.lg)+'</small>':''))+'</div><button type="button" data-pd="'+x.id+'"'+(k.got?' data-u="1"':'')+'>'+esc(k.got?t.u:t.b)+'</button></div>';}
/* A ordine inviato: cosa si è preso; a ordine finito, cosa è arrivato. */
function pdDone(s){var x=LAST&&LAST.plus;return !x||s==='refused'||s==='cancelled'?'':'<p class="v3pdd" role="status">⭐ '+pdF(s==='done'&&LAST.pe&&LAST.pe.s===2&&!x.f?pdT().ok:pdT().d,x.n,x.x)+'</p>';}
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('#v3cart .v3pd');if(!b)return;/* un tocco ferma il rullo; il tasto non si può premere prima di sapere cosa si aggiunge */if(b.classList.contains('run')){PD.go=1;b.classList.remove('run');var u=b.querySelector('.rl u');if(u)u.style.animation='none',u.style.transform='translateY(calc(var(--n)*-52px))';return;}
 b=e.target.closest('[data-pd]');if(!b)return;var id=b.getAttribute('data-pd'),un=b.getAttribute('data-u');if(PD.left>0)pdSet(un?'':id);cAdd(id,un?-1:1);if(un)sPop();else{sCrystal();fun('plus_add',id);}vib(12);renderCart();});
function smartSug(ids){""")
r("(sug.length?'<div class=\"v3sug v3s1\">","(PD.on&&!TM&&!TAV?pdRow():sug.length?'<div class=\"v3sug v3s1\">")
r("cpPaint();cpLoad();g2Paint();","if(CS==='cart')pdLoad();cpPaint();cpLoad();g2Paint();")
r("var body={ref:amRef(),","var body={plus:pdOrd(),ref:amRef(),")
r("if(k==='points'||k==='pointslog'){","if(k==='plus'){var pn=(cItem(PDS)||{}).n||'';pdSet('');/* non si ripropone in questa visita ciò che è appena stato rifiutato */PDN=true;try{sessionStorage.setItem('rosso_pdn','1');}catch(_){}PD.t=0;PD.left=0;pdLoad();window.__sig=null;CHK=false;renderCart();cErr(pdT().er.replace('{n}',pn));return;}if(k==='points'||k==='pointslog'){")
r("prize:j.prize||null,id:j.id,","prize:j.prize||null,plus:j.plus||null,id:j.id,")
r("CART={};CHG=[];SNAP=null;CHK=false;PTS=PTC","pdSet('');PD.t=0;CART={};CHG=[];SNAP=null;CHK=false;PTS=PTC")
r("+sum+pzh+(s==='done'&&LAST.pts","+sum+pzh+pdDone(s)+(s==='done'&&LAST.pts")
css=""".v3pd{display:grid;grid-template-columns:52px 1fr auto;gap:10px;align-items:center;padding:8px 10px;border-radius:14px;background:#ffd60a;color:#0b0d10}.v3pd .rl{display:block;width:52px;height:52px;overflow:hidden;border-radius:12px;background:#0b0d10}.v3pd .rl img{display:block;width:52px;height:52px;object-fit:contain}.v3pd .rl u{display:block;text-decoration:none;animation:v3rl 2s cubic-bezier(.15,.75,.25,1) both}@keyframes v3rl{from{transform:none}to{transform:translateY(calc(var(--n)*-52px))}}.v3pd>i{font-style:normal;font-size:1.7rem;text-align:center}.v3pd div{min-width:0;text-align:left;display:grid;gap:2px}.v3pd b{font:900 1rem/1.1 Inter,system-ui,sans-serif;text-transform:uppercase;letter-spacing:.01em}.v3pd div>span,.v3pd em{font:700 .84rem/1.2 Inter,system-ui,sans-serif;font-style:normal}.v3pd span span{font:inherit}.v3pd em{font-weight:900}.v3pd small{font:600 .72rem/1.25 Inter,system-ui,sans-serif;color:#2b2500}.v3pd button{min-height:48px;padding:0 13px;border:0;border-radius:12px;background:#0b0d10;color:#ffd60a;font:800 .9rem/1 Inter,system-ui,sans-serif;cursor:pointer}.v3pd button:focus-visible{outline:3px solid #0b0d10;outline-offset:2px}.v3pd.got button{background:transparent;color:#0b0d10;box-shadow:inset 0 0 0 1.5px #0b0d10}.v3pd div>:not(b),.v3pd button{transition:opacity .25s}.v3pd.run div>:not(b),.v3pd.run button{opacity:0;visibility:hidden}.v3pdd{margin:0;padding:9px 12px;border-radius:14px;border:1.5px solid #ffd60a;background:rgba(255,214,10,.08);color:#ffe45c;font:700 .86rem/1.3 Inter,system-ui,sans-serif;text-align:left}@media(max-width:340px){.v3pd{grid-template-columns:1fr auto}.v3pd .rl,.v3pd>i{display:none}}"""
r('var CSS_STAGE="','var CSS_STAGE="'+css)
open(sys.argv[2],'w',newline='',encoding='utf8').write(s)
