# N-07: barra, Home, «Il mio QR». Uso: build_n7.py client_src client_dst worker_src worker_dst  (partenza: wk240 e wk241 / wk242t)
import sys,json,os,re
H=os.path.dirname(os.path.abspath(__file__));A=sys.argv[1:];rd=lambda n:open(H+'/'+n).read()
s=open(A[0],newline='').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
r('"/* «Giochi e premi» (A5, 28/12/2026) */',json.dumps(rd('barra.css'),ensure_ascii=False)+'+"/* «Giochi e premi» (A5, 28/12/2026) */')
# la Home di prima e il suo stile se ne vanno: una sola Home
i=s.index("function renderHome(){var d=D(),d3=D3()");j=s.index("/* ---------- menu «palco»",i);s=s[:i]+s[j:]
i=s.index("/* home */\n'#v3home .bg{");j=s.index("/* menu */",i);s=s[:i]+'\n'.join(l for l in s[i:j].split('\n')[1:] if not l.startswith("'#v3home"))+s[j:]
s=re.sub(r"#v3home \.bot\{[^}]*\}","",s);assert '#v3home .bg' not in s and '#v3home .mini' not in s,'resti della Home vecchia'
r("var MESQ=0;function meLoad(){",rd('barra.js')+"var MESQ=0;function meLoad(){")
r("function renderTabs(){var q=DQ();\n","function renderTabs(){if(!TM&&!TAV){n7Bar();actUpd();return;}TB.className='';TB.__h='';var q=DQ();\n")
r("var r=a.getAttribute('data-r');a.classList.toggle('on',r===CUR||","var r=a.getAttribute('data-r');if(TB.classList.contains('nb')){var o7=n7On(r);a.classList.toggle('on',o7);if(o7)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current');return;}a.classList.toggle('on',r===CUR||")
r("'#top':'menu'","'#top':'home'");r("'#hero':'menu'","'#hero':'home'")
# router: niente doppioni nella storia, passo dell'ordine, QR
r("CS=CS==='done'&&LAST?'done':!Object.keys(CART).length&&sgOn()?'done':'cart';soLoad(renderCart);renderCart();}","CS=CS==='done'&&LAST?'done':!Object.keys(CART).length&&sgOn()?'done':noPush&&!TM&&!TAV?csBack():'cart';}")
r("var id={home:'v3home',menu:'v3menu'","if(CUR==='carrello'&&CS==='done'&&LAST&&r!=='carrello'&&!LAST.ni){LAST.ni=1;lastSave();}var id={home:'v3home',menu:'v3menu'")
r("if(!noPush){try{history.pushState({v3:pr},'','#/'+pr);}catch(_){location.hash='#/'+pr;}}","n7Vid();if(r==='sub'&&k==='qr')qrShow();else qrHide();if(r==='menu'&&Date.now()-MO3>5000){MO3=Date.now();T3('menu_open',{k:'menu'});}var hs=history.state;if(!noPush&&location.hash!=='#/'+pr){try{history.pushState({v3:pr,n:(hs&&hs.n||0)+1},'','#/'+pr);}catch(_){location.hash='#/'+pr;}}else if(!hs||hs.v3!==pr)try{history.replaceState(Object.assign({},hs,{v3:pr}),'');}catch(_){}\n if(r==='carrello'){soLoad(renderCart);renderCart();}")
r("go3(x,null,true);return;}go3('menu',null,true);}","go3(x,null,true);return;}go3(LAND?'home':'menu',null,true);}")
r("addEventListener('popstate',function(){if(!xtPop())fromHash();});addEventListener('hashchange',fromHash);","addEventListener('popstate',function(){CSG=0;if(!xtPop())fromHash();});addEventListener('hashchange',function(){var s=history.state;if(s&&'#/'+s.v3===location.hash)return;fromHash();});")
r("if(CS==='info'){fitF();setTimeout(slSee,60);}}\n","if(CS==='info'){fitF();setTimeout(slSee,60);}csSync();cpPaint();cpLoad();}\n")
r("history.pushState(Object.assign({},history.state,{xt:1}),'')","history.pushState(Object.assign({},history.state,{xt:1}),'')")
# ingresso: chi arriva senza indirizzo trova la Home; chi arriva da un annuncio, dal tavolo o con un regalo va dritto al menu. La porta resta per chi apre il menu da fuori.
r("buildBook();all3();fromHash();fitTop();","LAND=!/^#./.test(location.hash)&&!adsFrom()&&!TAV&&!INSTQ&&!/[?&](cadeau|tavolo)=/.test(location.search);if(LAND||/^#\\/(?!menu)/.test(location.hash)){window.__door=1;try{sessionStorage.setItem('rosso_door','1');}catch(_){}}(function(){var s=history.state;if(s&&CSI[s.cs]){CSG=1;setTimeout(function(){CSG=0;},600);history.go(-CSI[s.cs]);}})();buildBook();all3();fromHash();fitTop();")
r("var CUR='home',SUBK='';","var CUR='home',SUBK='',LAND=false;")
r("function lastSave(){","function lastSave(){if(CUR!=='carrello')setTimeout(renderTabs,0);")
r("function soApply(j){","function soApply(j){setTimeout(function(){if(CUR==='home')renderHome();},0);")
r("setInterval(function(){if(!document.hidden&&CUR==='altro')renderMore();},60000);","setInterval(function(){if(!document.hidden&&CUR==='altro')renderMore();if(!document.hidden&&CUR==='home')renderHome();},60000);")
r("{CFG=c;renderHome();renderMore();}","{CFG=c;renderHome();renderMore();renderTabs();}")
r("function meSync(){","function meSync(){renderHome();renderTabs();if(CUR==='sub'&&SUBK==='qr')qrDraw();")
r("function meClose(){","function meClose(){setTimeout(renderTabs,300);")
r("e.target.closest('#v3more [data-fg]')","e.target.closest('#v3more [data-fg],#v3home [data-fg]')")
# «Altro» di chi è entrato: solo le voci che non sono già nella barra, più «Prenota»
r("preferenze:['Bell','#ff8ad1'],giochi:['Trophy','#ff3b44']},VOK={","preferenze:['Bell','#ff8ad1'],giochi:['Trophy','#ff3b44'],prenota:['Calendar','#5b8dff']},VOK={prenota:'@book',")
r(":Object.keys(FV)).filter(function(x){return Object.prototype.hasOwnProperty.call(FV,x)&&VOK[x];});",":['profilo','ordini','giochi','preferenze']).concat('prenota').filter(function(x,i,a){return Object.prototype.hasOwnProperty.call(FV,x)&&VOK[x]&&a.indexOf(x)===i&&x!=='transazioni'&&n7Items().indexOf(x)<0;});if(n7Items().indexOf('rete')<0)ls.push('rete');")
r("m=t.m[x==='preferenze'&&!CFG.avvisi?'preferenze0':x];","m=x==='prenota'?[t.p,t.ps]:t.m[x==='preferenze'&&!CFG.avvisi?'preferenze0':x];")
i=s.index("<button type=\"button\" class=\"fw\" data-fg=\"@me\">");j=s.index("'<div class=\"fg n'+ls.length",i);s=s[:i]+"'+"+s[j:]
r("}).join('')+'</div>'+(ls.length<7?or+bk:'');}","}).join('')+'</div>';}")
# sottopagine: «Indietro» vuol dire un passo indietro
s=s.replace("$3('v3sb').innerHTML=ICO.back+esc(fT().mine);","$3('v3sb').innerHTML=ICO.back+esc(D3().back);").replace("$3('v3sb').innerHTML=ICO.back+esc(d3.backMore);","$3('v3sb').innerHTML=ICO.back+esc(d3.back);")
assert 'esc(fT().mine)' not in s and 'esc(d3.backMore)' not in s
r("if(t.closest('#v3sb')){vib(10);go3('altro');return;}","if(t.closest('#v3sb')){vib(10);var h7=history.state;if(h7&&h7.n>0)history.back();else go3(meIn()&&['qr','rete'].indexOf(SUBK)<0?'altro':'home');return;}")
s=s.replace("k==='rete'?fT().m.rete[0]:''","k==='rete'?fT().m.rete[0]:k==='qr'?n7().qr:k==='arcade'?prT().ti:''")
r("SUBK==='pref'?fT().pref:'';}}","SUBK==='pref'?fT().pref:SUBK==='qr'?n7().qr:$3('v3st').textContent;}}")
# Wallet: saldo che si tocca, niente uscite che non c'entrano
r("'<div class=\"mcard'+(has?' on':'')+'\"><small>'","'<button type=\"button\" data-n7=\"mov\" class=\"mcard'+(has?' on':'')+'\"><small>'")
r("'<span>'+esc(t.pts.replace('{p}',ME.points))+'</span>')+'</div>'+","'<span>'+esc(t.pts.replace('{p}',ME.points))+'</span>')+'<i class=\"mmv\">'+esc(n7().mv)+' ›</i></button>'+")
r("<a class=\"mbt gh\" href=\"https://play.google.com/store/apps/details?id=app.fivex5.android\"","<a class=\"mlk\" href=\"https://play.google.com/store/apps/details?id=app.fivex5.android\"")
r("'<button type=\"button\" class=\"mbt'+(!ME.down&&!ME.member?' gh':'')+'\" id=\"v3mec\">'+esc(go)+'</button><div class=\"mft\">","(MNEXT||MDID?'<button type=\"button\" class=\"mbt'+(!ME.down&&!ME.member?' gh':'')+'\" id=\"v3mec\">'+esc(MNEXT?go:'OK')+'</button>':'')+'<div class=\"mft\">")
# Rete: QR dell'invito e «Invita» con la condivisione del telefono
r("'<code>'+esc(v.invite.replace(/^https:\\/\\//,''))+'</code><div>","'<div class=\"rqr\">'+qrSvg(v.invite)+'<span><p>'+esc(n7().rq)+'</p><button type=\"button\" class=\"v3b red rinv\" data-n7=\"rinv\">'+esc(n7().ivb)+'</button></span></div><code>'+esc(v.invite.replace(/^https:\\/\\//,''))+'</code><div>")
# carrello: i punti; dopo l'invio: una riga sola per tenerli
r("(TM||!hwRow()?'':'<p class=\"v3hw\">'+hwRow()+'</p>')+'<div class=\"v3tt one\">","cpRow()+(TM||!hwRow()?'':'<p class=\"v3hw\">'+hwRow()+'</p>')+'<div class=\"v3tt one\">")
r("""<div class="v3ch'+(nn>4?' sm':'')+'">'""","""<div class="v3ch'+(TM?'':' mb')+(nn>4?' sm':'')+'">'""")
r("""'</div><h2>'+esc(d.yours)+'</h2></div><div class="v3cb v3cl'""","""'</div><h2>'+(TM?'':'<a href="#/menu">‹ '+esc(n7().mn)+'</a>')+esc(d.yours)+'</h2></div><div class="v3cb v3cl'""")
r("x.classList.toggle('v3dn',CS==='done');","x.classList.toggle('v3dn',CS==='done');x.classList.toggle('v3nb',!TM&&!TNX&&CS!=='done'&&cartN()>0);")
r("""if(m&&CUR==='menu'){e.preventDefault()""","""if(m&&CUR==='menu'&&document.documentElement.classList.contains('barup')){e.preventDefault()""")
r("(!TAV&&ME&&!(meIn()&&ME.member)&&!LAST.jn&&s!=='refused'&&s!=='cancelled'?'<div class=\"v3af\"><b>★ '+esc(MTL().after)+'</b><span>'+esc(MTL().afterS)+'</span></div><div id=\"v3bnd\"></div>':'')","(!TAV&&ME&&!(meIn()&&ME.member)&&!LAST.jn&&!LAST.ni&&s!=='refused'&&s!=='cancelled'?'<div class=\"v3kl\"><b>★ '+esc(n7().keep)+'</b><div id=\"v3bnd\"></div></div>':'')")
r("'<button type=\"button\" class=\"v3b\" id=\"v3newo\">'+esc(d.newO)+'</button></div>';}","(TAV?'<button type=\"button\" class=\"v3b\" id=\"v3newo\">'+esc(d.newO)+'</button>':'<div class=\"v3nw\"><button type=\"button\" class=\"v3b\" data-n7=\"home\">⌂ '+esc(n7().home)+'</button><button type=\"button\" class=\"v3b\" id=\"v3newo\">'+esc(d.newO)+'</button></div>')+'</div>';}")
# Wallet in cima a «Rete»: display, movimenti che scendono sotto, poi la rete. La pagina «Movimenti» a parte non c'è più.
r("s.id='v3mn_rete';s.className='v3pf v3net';s.hidden=true;main.appendChild(s);SEC.rete=s;","s.id='v3mn_rete';s.className='v3rete';s.hidden=true;main.appendChild(s);SEC.rete=s;var w=document.createElement('div');w.className='v3wal';w.hidden=true;s.appendChild(w);s.appendChild(SEC.movim);var n=document.createElement('div');n.id='v3net';n.className='v3pf v3net';s.appendChild(n);")
r("function rtDraw(){var el=SEC.rete,","function rtDraw(){walDraw();var el=$3('v3net')||SEC.rete.lastChild,")
r("SEC.rete.addEventListener('click'","SEC.rete.lastChild.addEventListener('click'")
r("if(a==='mov'){mnBox();MNF='up';go3('sub','movim');return;}","if(a==='mov'){mnBox();MNF='up';WOP=true;walDraw();mnShow('movim');$3('v3sc').scrollTop=0;return;}")
r("function go3(r,k,noPush){var pr=r;","function go3(r,k,noPush){if(r==='sub'&&k==='movim'){k='rete';WOP=true;}var pr=r;")
r("if(k==='rete'){s.hidden=false;rtShow();}","if(k==='rete'){s.hidden=false;rtShow();if(WOP&&meIn())mnShow('movim');}")
r("if(el.__h!==h){el.__h=h;el.innerHTML=h;}}\ndocument.addEventListener('click',function(e){var c=e.target.closest&&e.target.closest('.v3mn')","if(el.__h!==h){el.__h=h;el.innerHTML=h;}if(k==='movim')lpPaint();}\ndocument.addEventListener('click',function(e){var c=e.target.closest&&e.target.closest('.v3mn')")
r("B.er=0;B.v=x[1].n;rtDraw();","B.er=0;B.v=x[1].n;rtDraw();lpPaint();")
r("function meSync(){renderHome();","function meSync(){renderHome();walDraw();if(WOP&&CUR==='sub'&&SUBK==='rete'&&meIn()&&!mnBox().movim.l)mnShow('movim');")
r("b.onclick=function(){MNEXT=null;MNEW=false;if(!meIn()","b.onclick=function(){if(meIn()&&ME.member&&CUR!=='carrello'){WOP=true;MNF='all';go3('sub','rete');return;}MNEXT=null;MNEW=false;if(!meIn()")
r("+m.points+' <small>'+esc(t.pt)+'</small></strong></div>'","+rtN(m.points)+' <small>RC</small></strong></div>'")
s=s.replace("esc(meIn()?fT().mine:D3().backMore)","esc(D3().back)");assert 'fT().mine' not in s
r("  renderTabs();barUp(false);"if s.count("  renderTabs();barUp(false);")else"renderTabs();barUp(false);","renderTabs();barUp(false);v3mb();")
r("function meSync(){","function v3mb(){document.documentElement.classList.toggle('v3mb',meIn()&&ME.member===true&&CUR!=='carrello'&&CUR!=='menu');}\nfunction meSync(){v3mb();")
open(A[1],'w',newline='').write(s)
s=open(A[2],newline='').read()
r(" if(p==='/api/me/net')return meNet(env,req);"," if(p==='/api/me/net')return meNet(env,req);\n /* «Il mio QR» (N-07): lo dà YouFive, a tempo e solo a chi ha il gettone. */\n if(p==='/api/me/qr'){const s=await meSess(env,req);if(!s||!s.ft)return meJ({ok:false,reason:'expired'},401);const x=await taFive(env,'/site-qr',{token:s.ft},8000),j=x.j||{};if(j.error==='SESSION_EXPIRED')return meJ({ok:false,reason:'expired'},401);if(x.s!==200)return meJ({ok:false,reason:'off'},503);return meJ(j.member===true&&/^[0-9a-f-]{36}$/.test(j.code||'')?{ok:true,member:true,code:j.code,seconds:Math.min(600,Math.max(30,+j.seconds||60))}:{ok:true,member:false});}")
r("needsProfile:j.needsProfile===true}});}","needsProfile:j.needsProfile===true,...(j.today&&Array.isArray(j.today.levels)?{today:{points:n(j.today.points),cashback:n(j.today.cashback),levels:[0,1,2,3,4].map(i=>n(j.today.levels[i]))}}:{}),...(j.activity?{activity:{active:j.activity.active===true,days:n(j.activity.days),total:n(j.activity.total),exempt:j.activity.exempt===true,suspended:j.activity.suspended===true}}:{})}});}")
if 'simFive' in s:
    r("site-network|site-prize)$/","site-network|site-prize|site-qr)$/");r(" /* Rete FINTA",rd('sim.js')+" /* Rete FINTA");r("ref/PROVA-FINTA',needsProfile:false","ref/PROVA-FINTA',needsProfile:false,today:{points:37,cashback:0,levels:[25,12,0,0,0]},activity:{active:true,days:23,total:30,exempt:false,suspended:false}")
open(A[3],'w',newline='').write(s)
