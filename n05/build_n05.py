# N-05 «Svuota tutto + Segui il tuo ordine». Uso: build_n05.py client_src client_dst worker_src worker_dst
import sys,json,os
H=os.path.dirname(os.path.abspath(__file__));A=sys.argv[1:]
s=open(A[0],newline='').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
r("s.textContent=\"\\n.v3dn .v3ok{padding","s.textContent="+json.dumps(open(H+'/segui.css').read(),ensure_ascii=False)+"+\"\\n.v3dn .v3ok{padding")
r("function phT(s,d){",open(H+'/segui.js').read()+"function phT(s,d){")
# cestino: due tocchi, nella pagina
BT="'<button type=\"button\" id=\"v3clr\" aria-label=\"'+esc(sgT().clr)+'\"><svg viewBox=\"0 0 24 24\" aria-hidden=\"true\"><path d=\"M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13M10 11v5M14 11v5\"/></svg><span>'+esc(sgT().clr2)+'</span></button>'"
r("(TM?'<small class=\"v3tn\">🍽 '+esc(tName())+'</small>':stepper(0))+'<h2>'+esc(d.yours)+'</h2></div><div class=\"v3cb v3cl'+den+'\">'+ch+","'<div class=\"v3hr\">'+(TM?'<small class=\"v3tn\">🍽 '+esc(tName())+'</small>':stepper(0))+"+BT+"+'</div><h2>'+esc(d.yours)+'</h2></div><div class=\"v3cb v3cl'+den+'\">'+(TM?'':sgBar())+ch+")
r("+'</h2></div><div class=\"v3cb\">'+ch+'<p class=\"v3em\">'","+'</h2></div><div class=\"v3cb\">'+(TM?'':sgBar())+ch+'<p class=\"v3em\">'")
r(" if((b=t.closest('[data-rm]'))){"," if((b=t.closest('#v3clr'))){if(!b.classList.contains('on')){b.classList.add('on');vib(8);clearTimeout(b._t);b._t=setTimeout(function(){b.classList.remove('on');},3500);return;}clearTimeout(b._t);CART={};CHG=[];SNAP=null;CHK=false;UP.sig='';coEnd();cSave();sPop();vib([10,30,20]);T3('click',{k:'svuota'});CS='cart';renderCart();return;}\n if(t.closest('.v3sgb')){CS='done';stPoll();renderCart();$3('v3cart').scrollTop=0;return;}\n if(t.closest('#v3sgi')){instGo();return;}\n if((b=t.closest('[data-rm]'))){")
# la pagina dopo l'invio: passi al posto della sola icona
r("+'<div class=\"v3dh '+s+'\">'+h+'</div>'+sum+","+'<div class=\"v3dh '+s+(sgAt(s)?' stp':'')+'\">'+h+'</div>'+(sgAt(s)?sgList(s)+(sgEnd(s)?'':sgKeep()):'')+sum+")
i=s.index("var STT=null;function stPoll()");k=s.index("\n",i)
s=s[:i]+"""var STT=null;/* Lo stato arriva dal server ogni 8 secondi. Una risposta che manca non cancella ciò che si sa: dopo due tentativi lo si dice. */
function stGet(){var o=LAST;if(!o)return;fetch('/api/order/st?id='+o.id+'&k='+o.k,{cache:'no-store'}).then(function(r){return r.json();}).then(function(j){if(LAST!==o)return;if(!j||!j.ok)throw 0;var was=sgS(o),pt=o.pt,f=SGF,h=JSON.stringify(o.h);SGF=0;o.st=j.status;o.pt=j.ptime||o.pt;if(j.h)o.h=j.h;if(j.total!=null&&!o.tot)o.tot=j.total;if(j.code)o.code=j.code;lastSave();var now=sgS(o);
 if(was!==now){if(now==='confirmed')sChord();else if(!sgEnd(now)||now==='done')sDing();vib([20,40,20]);}if(was!==now||pt!==o.pt||f>1||h!==JSON.stringify(o.h))sgShow();if(sgEnd(now))clearInterval(STT);}).catch(function(){if(LAST===o&&++SGF===2)sgShow();});}
function stPoll(){clearInterval(STT);SGF=0;if(!LAST)return;stGet();STT=setInterval(stGet,8000);}
document.addEventListener('visibilitychange',function(){if(!document.hidden&&sgOn())stGet();});addEventListener('online',function(){if(sgOn())stGet();});"""+s[k:]
r("if(j.status==='confirmed')sChord();renderDone();}});return;}","if(j.status==='confirmed')sChord();stPoll();renderDone();}});return;}")
# un ordine nuovo non cancella quello in corso
r("if(t.closest('#v3newo')){resetAll();return;}","if(t.closest('#v3newo')){resetAll(sgOn());return;}")
r("function resetAll(){coEnd();WAOUT=false;clearInterval(STT);LAST=null;try{localStorage.removeItem('rosso_last');}catch(_){}CART={}","function resetAll(keep){coEnd();WAOUT=false;if(!keep){clearInterval(STT);LAST=null;try{localStorage.removeItem('rosso_last');}catch(_){}}CART={}")
r("var lOk=LAST.id&&LAST.k&&Date.now()-LAST.ts<108e5&&['done','refused','cancelled'].indexOf(LAST.st)<0&&!Object.keys(CART).length,lWa=false;","var lOk=sgLive(LAST),lWa=false,lCr=!!Object.keys(CART).length;")
r("LAST.party=1;lastSave();CS='done';if(lWa||/^#?\\/?$/.test(location.hash))location.hash='#/carrello';stPoll();}","LAST.party=1;lastSave();if(!lCr||lWa){CS='done';if(lWa||/^#?\\/?$/.test(location.hash))location.hash='#/carrello';}stPoll();}")
r("L'ordine in corso si ritrova per tre ore, anche se","L'ordine in corso si ritrova finché non è chiuso, anche se")
r("if(r==='carrello'){CS=CS==='done'?'done':'cart';","if(r==='carrello'){CS=CS==='done'&&LAST?'done':!Object.keys(CART).length&&sgOn()?'done':'cart';")
r("g.innerHTML='<b>'+esc(nvC().go)+'</b><em>'+(n?eur(t)+' €':'')+'</em>';","var sg=!n&&sgOn();if(sg)g.disabled=false;g.classList.toggle('seg',sg);g.innerHTML=sg?'<b>'+esc(sgT().my)+'</b><em>'+esc(sgLine())+'</em>':'<b>'+esc(nvC().go)+'</b><em>'+(n?eur(t)+' €':'')+'</em>';")
r("if(SO&&cartN()){TMV=false;go3('carrello');}return;}","if(SO&&cartN()){TMV=false;if(CS==='done')CS='cart';go3('carrello');}else if(sgOn()){CS='done';go3('carrello');}return;}")
open(A[1],'w',newline='').write(s)
# server
s=open(A[2]).read()
r("'jn TEXT','me TEXT']){try","'jn TEXT','me TEXT','cu TEXT']){try")
r("'jn','me','so_rk']","'jn','me','cu','so_rk']")
r("const r=await env.DB.prepare('SELECT status,num,slot,mode,code,ptime,total,CASE","const r=await env.DB.prepare('SELECT status,num,slot,mode,code,ptime,total,hist,CASE")
r("if(!r)return SOJ({ok:false},404);return SOJ({ok:true,...r});}","if(!r)return SOJ({ok:false},404);/* al cliente vanno solo passaggio e ora, mai chi l'ha fatto */let hs=[];try{hs=JSON.parse(r.hist||'[]').map(x=>[String(x[0]),+x[1]||0]).slice(-12);}catch(e){}delete r.hist;return SOJ({ok:true,...r,h:hs});}")
# chi è entrato con il suo account ritrova l'ordine anche in YouFive: si ricorda l'impronta della sua sessione, mai la sola email scritta
r("if(ctx&&ctx.waitUntil&&o.id===id)ctx.waitUntil(soFive(","if(o.id===id&&!test)try{const x=await meSess(env,req);if(x&&x.ft&&(!email||x.email===email)){o.cu=await pzSha('me'+meTok(req));await env.DB.prepare('UPDATE site_orders SET cu=?2 WHERE id=?1').bind(id,o.cu).run();}}catch(e){}\n if(ctx&&ctx.waitUntil&&o.id===id)ctx.waitUntil(soFive(")
r(" for(let i=0;i<tries;i++){if(i)await new Promise(r=>setTimeout(r,1500*i));try{let r=await soFivePost(env,'/site-order',full,7000);"," if(o.cu&&!test)try{await meTable(env);const x=await env.DB.prepare('SELECT ft FROM site_me WHERE h=?1 AND exp>?2').bind(o.cu,Date.now()).first();if(x&&/^[0-9a-f]{64}$/.test(x.ft||''))full.session=x.ft;}catch(e){}\n for(let i=0;i<tries;i++){if(i)await new Promise(r=>setTimeout(r,1500*i));try{let r=await soFivePost(env,'/site-order',full,7000);\n   if(r.status===400&&full.session){delete full.session;r=await soFivePost(env,'/site-order',full,7000);}")
open(A[3],'w').write(s)
