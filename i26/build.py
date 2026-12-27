import re
R='/home/claude/rosso-media/wk/';B='/home/claude/rosso-local/bench/'
c=open(R+'wk199.js').read()
def r(a,b,n=1):
    global c
    assert c.count(a)==n,(c.count(a),a[:90]); c=c.replace(a,b)
r("if(CS==='info')draftKeep();CS=b.getAttribute('data-cs')","if(CS==='info')infKeep();CS=b.getAttribute('data-cs')")
r("m=z(m).slice(0,60);if(!m)return;","if(/navigation_performance_logger|Java object is gone/i.test(m+' '+f))return;/* strumento interno di Facebook, non e' un errore del sito */m=z(m).slice(0,60);if(!m)return;")
# ---- 5 bottone su una riga
for a,b in [("CONFIRMER ET ENVOYER MA COMMANDE","Envoyer ma commande"),("CONFERMA E INVIA IL MIO ORDINE","Invia il mio ordine"),("CONFIRM AND SEND MY ORDER","Send my order"),("BEVESTIGEN EN BESTELLING VERSTUREN","Bestelling versturen")]: r("send:'"+a+"'","send:'"+b+"'")
# ---- 3 dati: quelli dell'account non si scrivono tra quelli ricordati dal telefono
r("""var cu={};try{cu=JSON.parse(localStorage.getItem('rosso_cust')||'{}')||{};}catch(_){}
 if(meIn()){cu.e=ME.email;var cc=ME.cust||{};cu.n=cu.n||cc.name;cu.p=cu.p||cc.phone;cu.a=cu.a||cc.addr;}
 var dr=draftGet(),dsl=dr.slot&&(dr.slot==='asap'?SOP():SLA().indexOf(dr.slot)>=0)?dr.slot:(dr.slot?'':(SOP()?'asap':(SLA()[0]||'')));""",
"""var cu=cuGet();
 /* L'ora la sceglie sempre il cliente (I-26, 27/12/2026): resta solo quella che ha già toccato in questo ordine, se è ancora libera. */
 var dr=draftGet(),dsl=dr.slot&&(dr.slot==='asap'?SOP():SLA().indexOf(dr.slot)>=0)?dr.slot:'';""")
i=c.index("function infKeep(){");j=c.index("\n",i)
c=c[:i]+"""/* Di chi sono i dati (I-26): quelli scritti da ospite restano su questo telefono («rosso_cust»); quelli di chi è entrato vivono nel suo account e, durante l'ordine, solo in questa scheda. Uscendo non resta niente dell'account. */
var CUW=0;
function cuRaw(){try{return JSON.parse(localStorage.getItem('rosso_cust')||'{}')||{};}catch(_){return {};}}
function cuGet(){var g=cuRaw();if(!meIn())return g;var m=draftGet().m||{},a=ME.cust||{},w=g.w&&Date.now()-g.w<18e5;return {n:m.n||(w?g.n||a.name:a.name||g.n),p:m.p||(w?g.p||a.phone:a.phone||g.p),a:m.a||(w?g.a||a.addr:a.addr||g.a),e:ME.email,no:g.no};}
function cuSet(o){if(meIn()){var m=draftGet().m||{},k;for(k in o)m[k]=o[k];draftSet({m:m});return;}var g=cuRaw();for(var x in o)g[x]=o[x];if(CUW)g.w=CUW;try{localStorage.setItem('rosso_cust',JSON.stringify(g));}catch(_){}}
function cuOut(){var g=cuRaw(),a=ME&&ME.cust||{},t=function(v){return String(v||'').trim().toLowerCase();},n=function(v){return String(v||'').replace(/\\D/g,'').slice(-9);};if(ME&&t(g.e)===t(ME.email))delete g.e;if(a.name&&t(g.n)===t(a.name))delete g.n;if(a.phone&&n(g.p)===n(a.phone))delete g.p;if(a.addr&&t(g.a)===t(a.addr))delete g.a;delete g.w;try{localStorage.setItem('rosso_cust',JSON.stringify(g));sessionStorage.removeItem('rosso_draft');}catch(_){}window.__form=null;}
document.addEventListener('input',function(e){if(e.target&&/^v3c(nm|ph|em|ad)$/.test(e.target.id||''))CUW=Date.now();},true);
function infKeep(){if(CS!=='info'||!$3('v3cnm'))return;var o={};[['n','v3cnm'],['p','v3cph'],['e','v3cem'],['a','v3cad']].forEach(function(x){var i=$3(x[1]),v=i?i.value.trim():'';if(v)o[x[0]]=v;});cuSet(o);draftKeep();}"""+c[j:]
r("""try{localStorage.setItem('rosso_cust',JSON.stringify({n:f.name,p:f.phone,e:f.email,a:f.addr||(JSON.parse(localStorage.getItem('rosso_cust')||'{}').a||''),no:''}));}catch(_){}return f;}""",
"""var cs={n:f.name,p:f.phone,e:f.email,no:''};if(f.addr)cs.a=f.addr;cuSet(cs);return f;}""")
r("body:'{}'}).then(function(){if(ME&&ME.gift)gfDrop();","body:'{}'}).then(function(){if(ME&&ME.gift)gfDrop();cuOut();")
r("function meForm(){MST='form';if(!MF.first&&!MF.last){var c={};try{c=JSON.parse(localStorage.getItem('rosso_cust')||'{}')||{};}catch(_){}","function meForm(){MST='form';if(!MF.first&&!MF.last){var c=cuGet();")
# ---- 3 ora: si apre il giorno, poi l'ora, il quarto lo tocca il cliente
r("function slHtml(v){var d=SLD(),q=DQ(),k=slDay(v),","var SLK=0,SLH='',SLP={fr:'Touchez une heure',it:'Tocca un’ora',en:'Tap a time',nl:'Tik op een uur'},SLQ={fr:'Puis le quart d’heure',it:'Poi il quarto d’ora',en:'Then the quarter',nl:'Dan het kwartier'};\nfunction slFree(d,i){return d[i]&&(d[i].s.length||(!i&&SOP()));}\nfunction slHtml(v){var d=SLD(),q=DQ(),k=v?slDay(v):SLK;if(d&&!v&&!slFree(d,k)){k=0;while(k<d.length-1&&!slFree(d,k))k++;SLK=k;}var ")
r("var b=function(t){return '<button type=\"button\" data-sl=\"'+t+'\" class=\"'+(v===t?'on':'')","var b=function(t){return '<button type=\"button\" data-sl=\"'+t+'\" class=\"'+(v===t?'on':'')") if False else None
r("function slOre(v,k,s,as){var H=[],a=as&&v==='asap',h=a?'':slHr(s.indexOf(v)>=0?v:s[0]||'');s.forEach(function(t){var x=slHr(t);if(H.indexOf(x)<0)H.push(x);});",
  "function slOre(v,k,s,as){var H=[],a=as&&v==='asap',h;s.forEach(function(t){var x=slHr(t);if(H.indexOf(x)<0)H.push(x);});h=a?'':s.indexOf(v)>=0?slHr(v):H.indexOf(SLH)>=0?SLH:'';")
r("""class="v3sl v3sq">'+(a?as:h?""","""class="v3sl v3sq'+(h||a?'':' hint')+(h&&!v?' ora':'')+'">'+(a?as:h?""")
r("""+h+':'+m+'</button>';}).join(''):'')+'</div>';}""","""+h+':'+m+'</button>';}).join(''):'<p class="v3sh">👆 '+esc(SLP[L()]||SLP.fr)+'</p>')+'</div>'+(h&&!v?'<p class="v3sh v3sz" role="status">'+esc(SLQ[L()]||SLQ.fr)+'</p>':'');}
/* Cambiare giorno o ora non sceglie niente al posto del cliente: si aprono solo gli orari. */
function slZero(k,h){SLK=k;SLH=h||'';$3('v3cw').value='';draftSet({slot:''});cErr('');$3('v3slw').innerHTML=slHtml('');vib(6);}""")
i=c.index("function slOra(x){");j=c.index("\n",i)
c=c[:i]+"function slOra(x){if(x==='asap')return slSet('asap');var v=$3('v3cw').value,k=v?slDay(v):SLK;if(v&&v!=='asap'&&slHr(v)===x)return;slZero(k,x);}"+c[j:]
r("function slPick(i){var d=SLD()[i],v=!i&&SOP()?'asap':d.s[0];slSet(v);}","function slPick(i){var v=$3('v3cw').value;if(v&&slDay(v)===i)return;slZero(i,'');}")
r("$3('v3cw').value=b.getAttribute('data-sl');draftSet({slot:b.getAttribute('data-sl')});cErr('');[].slice","$3('v3cw').value=b.getAttribute('data-sl');$3('v3cart').querySelectorAll('.v3sz').forEach(function(x){x.remove();});draftSet({slot:b.getAttribute('data-sl')});cErr('');[].slice")
r("if(!f.slot){cGo('.v3sl');return cErr(d.er.slot),null;}","if(!f.slot){var so1=$3('v3slw');if(so1)so1.classList.add('ko');cGo('.v3sl');return cErr(slHint()),null;}")
r("function slSet(v){","function slHint(){return {fr:'Choisissez l’heure de votre commande.',it:'Scegli l’ora del tuo ordine.',en:'Choose the time of your order.',nl:'Kies het uur van je bestelling.'}[L()]||'Choisissez l’heure de votre commande.';}\nfunction slSet(v){")
# ---- 1 campi: etichetta dentro la riga, testo sempre intero
r("""'<label>'+esc(d.em)+'<input id="v3cem" type="email" inputmode="email" autocomplete="email" placeholder="nom@exemple.be\"""","""'<label class="v3l1"><span class="v3lb">'+lbA(d.em)+'</span><input id="v3cem" type="email" inputmode="email" autocomplete="email" placeholder="nom@exemple.be\"""")
r("""'<div class="two"><label>'+esc(d.name)+'<input id="v3cnm\"""","""'<div class="two"><label class="v3l1"><span class="v3lb">'+esc(d.name)+'</span><input id="v3cnm\"""")
r("""<label>'+esc(d.phone)+'<span class="v3tel"><i>+32</i>""","""<label class="v3l1"><span class="v3lb">'+esc(d.phone)+'</span><span class="v3tel"><i>+32</i>""")
r("""'<label>'+esc(d.addr)+'<input id="v3cad" ""","""'<label class="v3l1"><span class="v3lb">'+lbA(d.addr)+'</span><input id="v3cad" placeholder="'+esc(lbB(d.addr))+'" """)
r("""'<label>'+esc(d.note)+'<textarea id="v3cno" rows="2" maxlength="300">'""","""'<label class="v3l1"><span class="v3lb">'+lbA(d.note)+'</span><textarea id="v3cno" rows="2" maxlength="300" placeholder="'+esc(lbB(d.note))+'">'""")
r("function cErr(t){","""/* Etichetta corta sul telefono, intera al computer. */
function lbA(t){var i=t.indexOf(' (');return i<0?esc(t):esc(t.slice(0,i))+'<em>'+esc(t.slice(i))+'</em>';}
function lbB(t){var m=/\\((.*)\\)/.exec(t);return m?m[1]:'';}
/* Un dato lungo si legge intero: il carattere si stringe quando il campo non è in uso (I-26). */
function fitF(){['v3cnm','v3cph','v3cem','v3cad'].forEach(function(k){var e=$3(k);if(!e)return;e.style.removeProperty('font-size');if(document.activeElement===e||!e.value)return;var s=parseFloat(getComputedStyle(e).fontSize);while(e.scrollWidth>e.clientWidth&&s>10){s-=.5;e.style.setProperty('font-size',s+'px','important');}});}
document.addEventListener('focusin',function(e){if(e.target&&/^v3c(nm|ph|em|ad)$/.test(e.target.id||''))e.target.style.removeProperty('font-size');});document.addEventListener('focusout',function(){setTimeout(fitF,0);});window.addEventListener('resize',function(){setTimeout(fitF,60);});
function cErr(t){""")
r("if(CS==='info')setTimeout(slSee,60);}","if(CS==='info'){fitF();setTimeout(slSee,60);}}")
# mappa: sul telefono basso si apre con un tocco, senza spingere fuori il resto
r("""var map='<iframe""","""var map='<button type="button" class="v3gm" data-gm aria-label="'+esc(DQ().addr.split(' (')[0])+'">🗺</button><iframe""")
r(""" if((b=t.closest('#v3cart [data-sd]')))""",""" if(t.closest('[data-gm]')){$3('v3cf').classList.toggle('mp');return;}
 if((b=t.closest('#v3rw [data-rv]'))){rwTab(b.getAttribute('data-rv'));return;}
 if((b=t.closest('#v3cart [data-sd]')))""")
# ---- 2 riquadro dei punti a linguette: si vede una scelta alla volta
r("function rwPaint(){","""var RWV='',RWT={fr:['Déjà inscrit','Je m’inscris','Points seuls','Sans'],it:['Già iscritto','Mi iscrivo','Solo punti','Senza'],en:['Member','Sign up','Points only','None'],nl:['Al lid','Inschrijven','Alleen punten','Zonder']};
function rwSt(){return JN?'j':PTS?'p':AUT?'a':'n';}
function rwTab(k){var f=window.__form||{};if(k==='a'){PTS=JN=PTC=false;AUT=true;RWV='';}else if(k==='n'){PTS=JN=AUT=false;PTC=true;RWV='';}else if(k==='p'){if(f.email){PTS=PTC=true;JN=false;RWV='';}else RWV='p';}else if(!JN){RWV='j';if(PTS){PTS=false;AUT=true;PTC=true;}}else RWV='';rwPaint();vib(6);}
function rwMail(f){return f.email?'':'<input id="v3rwe" type="email" inputmode="email" autocomplete="email" placeholder="'+esc(DQ().rwE)+'" value="'+esc(window.__rwe||(meIn()?ME.email||'':''))+'">';}
function rwTabs(e){var f=window.__form||{},st=rwSt(),v=RWV||st,d=DQ(),n=RWT[L()]||RWT.fr,x='';if(v==='j'&&!JN&&!jnOk())v=st;
 if(v==='a')x='<p class="v3au">🎁 '+esc(rwC().au.replace('{e}',e))+'</p>';
 else if(v==='j')x=JN?'<p class="v3au">'+esc(d.rwOn.replace('{e}',e))+' '+esc(rwC().jd+(knOn()?' '+knC().j:''))+'</p>':rwMail(f)+jnRow();
 else if(v==='p')x=st==='p'?'<p class="v3au">'+esc(d.rwOn.replace('{e}',e))+'<br>'+esc(rwC().pv2)+'</p>':rwMail(f)+'<button type="button" id="v3rwy">⭐ '+esc(rwC().y2)+'</button><p class="v3opt">'+esc(rwC().pv2)+'</p>';
 else x='<p class="v3opt">'+esc(nvC().opt)+'</p>';
 return '<div class="v3rt" role="group" aria-label="'+esc(d.rwT)+'">'+['a','j','p','n'].map(function(k,i){return k==='j'&&!JN&&!jnOk()?'':'<button type="button" data-rv="'+k+'" class="'+(k===v?'on':'')+(k===st?' st':'')+'" aria-pressed="'+(k===st)+'">'+(k===st?'✓ ':'')+esc(n[i])+'</button>';}).join('')+'</div><div class="v3rp">'+x+'</div>';}
document.addEventListener('input',function(e){if(e.target&&e.target.id==='v3rwe')window.__rwe=e.target.value;},true);
function rwPaint(){""")
i=c.index("  (PTS&&!JN&&knOn()?knRow(e):PTS?");j=c.index("+'<p class=\"v3wn\" id=\"v3rwr\"",i)
old=c[i:j]
new="""  (PTS&&!JN&&knOn()?knRow(e):!(meIn()&&ME.member)?rwTabs(e):(PTS?'<div class="v3rwa"><i>'+esc(d.rwOn.replace('{e}',e))+'</i><button type="button" id="v3rwx">'+esc(d.rwOff)+'</button></div><p class="v3jd">'+esc(f.email===ME.email?rwC().tn:rwC().pv2)+'</p>':AUT?'<p class="v3au">🎁 '+esc(rwC().au.replace('{e}',e))+'</p><button type="button" id="v3rwx">'+esc(d.rwOff)+'</button>':'<button type="button" id="v3rwb">'+esc(rwC().y)+'</button>')+'<p class="v3opt">'+esc(nvC().opt)+'</p>')"""
tail="+'<p class=\"v3opt\">'+esc(nvC().opt)+'</p>'"
c=c[:i]+new+c[j:]
r("id=\"v3rwr\" style=\"display:none\"></p>');}","id=\"v3rwr\" style=\"display:none\"></p>';}")
r("fm.email=em;window.__form=fm;PTS=PTC=true;JN=jb;rwPaint();return;}","fm.email=em;window.__form=fm;PTS=PTC=true;JN=jb;RWV='';rwPaint();return;}")
# ---- 4 invio: avanzamento vero e proprio sul bottone
r("b.disabled=true;b.textContent=d.sending;cErr('');SENDING=true;","b.disabled=true;b.classList.add('go');b.setAttribute('aria-busy','true');b.innerHTML='<i></i><span>'+esc(d.sending)+'</span>';cErr('');SENDING=true;")
r("b.disabled=false;b.textContent=d.send;return false;};","b.classList.remove('go');b.removeAttribute('aria-busy');b.disabled=false;b.textContent=d.send;return false;};")

# riga dei punti corta sul telefono basso, dettagli su due righe
r("""'</em><span>'+esc(d.rwP.replace('{p}',qp))+'</span>'""","""'</em><span>'+esc(d.rwP.replace('{p}',qp)).replace(/^(\\S+ \\S+)( .*)$/,'$1<i>$2</i>')+'</span>'""")
r("b.className='v3rw'+(PTS?' on':'');b.hidden=false;","b.className='v3rw'+(PTS?' on':'')+(PTS&&!JN&&knOn()?' kn':'');b.hidden=false;")
r("""'<div class="v3rv k"><div><span>'+esc(d.name)""","""'<div class="v3rv k"><div class="h"><span>'+esc(d.name)""")
r("""</b></div><div><span>'+esc(d.phone)+'</span><b>'+esc(f.phone)""","""</b></div><div class="h r"><span>'+esc(d.phone)+'</span><b>'+esc(f.phone)""")
r("""'<div><span>'+esc(d.addr.split(' (')[0])+'</span><b>'+esc(f.addr)""","""'<div class="w"><span>'+esc(d.addr.split(' (')[0])+'</span><b>'+esc(f.addr)""")
r("""'<div><span>'+esc(d.note.split(' (')[0])+'</span><b>'+esc(f.note)""","""'<div class="w"><span>'+esc(d.note.split(' (')[0])+'</span><b>'+esc(f.note)""")
r("function fitF(){","function lbC(){return {fr:'Adresse',it:'Indirizzo',en:'Address',nl:'Adres'}[L()]||'Adresse';}\nfunction fitF(){")
r("""<span class="v3lb">'+lbA(d.addr)+'</span>""","""<span class="v3lb"><em>'+esc(d.addr)+'</em><b>'+esc(lbC())+'</b></span>""")
r("""setTimeout(function(){GEO.q='';geoCheck(true)""","""P.classList.toggle('dl',CMODE==='delivery');setTimeout(function(){GEO.q='';geoCheck(true)""")

# ---- 27/12/2026 17:57 Maurizio: «questo doppio orario è fastidioso e non serve a nulla» -> un solo elenco, un tocco
i=c.index("function slOre(v,k,s,as){");j=c.index("/* Cambiare giorno o ora non sceglie",i)
c=c[:i]+"""function slOre(v,k,s,as){return '<div class="v3sl v3sq v3s1r" role="group">'+(as?'<button type="button" class="az'+(v==='asap'?' on':'')+'" data-sl="asap">⚡ '+SO.prep+' min</button>':'')+s.map(function(t){return '<button type="button" data-sl="'+t+'" class="'+(v===t?'on':'')+'">'+t.replace(SDY,'')+'</button>';}).join('')+'</div>';}
"""+c[j:]
r("/* Orari tutti in vista (27/12/2026): una riga con le ore, una con i quattro quarti dell'ora scelta. Pieno o passato = spento. */\nfunction slHr(t){return t.replace(SDY,'').slice(0,2);}\n","/* Un solo elenco di orari (Maurizio, 27/12/2026): si vedono tutti quelli liberi, un tocco sceglie. Pieno o passato non compare. */\n")
i=c.index("function slOra(x){");c=c[:i]+c[c.index("\n",i)+1:]
r("if((b=t.closest('#v3cart [data-so]'))){slOra(b.getAttribute('data-so'));return;}","")
r("$3('v3cart').querySelectorAll('.v3sz').forEach(function(x){x.remove();});","")
i=c.index("var SLK=0,SLH='',");c=c[:i]+"var SLK=0;"+c[c.index("\n",i):]
r("function slZero(k,h){SLK=k;SLH=h||'';","function slZero(k){SLK=k;");r("slZero(i,'');","slZero(i);")
r("/* Cambiare giorno o ora non sceglie","/* Cambiare giorno non sceglie")
c=re.sub(r"\.v3so(?: \.az| button\.on| button)?\{[^}]*\}","",c).replace(".v3so button,","")
css=r"""
.v3co .v3l1 .v3lb{font:inherit}#v3slw.ko{border-radius:14px;box-shadow:0 0 0 2px #ff3b44}#v3slw.ko:has(.v3sq .on){box-shadow:none}
body:has(#v3cart.on) #v3ck{display:none!important}
.v3co .v3s1r{display:grid!important;grid-template-columns:repeat(6,minmax(0,1fr))!important;gap:5px!important;min-height:0!important;padding:0!important;margin:0!important}.v3co .v3s1r button{height:36px!important;padding:0!important;font:800 .84rem/1 Inter,sans-serif!important;border-radius:10px}.v3co .v3s1r .az{grid-column:span 2}
@media(min-width:800px){.v3co .v3s1r{grid-template-columns:repeat(8,minmax(0,1fr))!important}}
@media(max-width:799px) and (max-height:760px){.v3co .v3s1r button{height:33px!important}}
@media(max-width:799px) and (max-height:620px){.v3co .v3s1r{gap:4px!important}.v3co .v3s1r button{height:30px!important;font-size:13px!important}}
.v3gm,.v3co .v3l1 .v3lb b{display:none}.v3co .v3l1 .v3lb em{font-style:normal}.v3rw span>i{font-style:normal}
@media(max-width:799px){.v3co .v3l1 .v3lb b{display:inline;font:inherit}}
#v3cs{white-space:nowrap;position:relative;overflow:hidden;padding-left:8px!important;padding-right:8px!important;font-size:clamp(.86rem,4.2vw,1.05rem)!important}#v3cs.go{opacity:1!important}#v3cs.go span{position:relative}#v3cs.go i{position:absolute;inset:0;background:rgba(255,255,255,.28);transform-origin:left;transform:scaleX(.04);animation:v3go 7s cubic-bezier(.1,.75,.3,1) forwards}@keyframes v3go{to{transform:scaleX(.94)}}
.v3ck4 .v3cb{display:flex!important;flex-direction:column}.v3ck4 .v3cb>*{flex:none}.v3ck4 .v3cb>.v3rv:not(.k){flex:0 1 auto;min-height:26px;overflow-y:auto}
.v3rt{display:flex;gap:4px;width:100%;margin:2px 0 0;padding:3px;border-radius:12px;background:#0d1118;border:1px solid #2a3240;box-sizing:border-box}.v3rw .v3rt button{flex:1 1 auto;min-width:0;height:34px;padding:0 5px;border:0;border-radius:9px;background:none;color:#cfd5db;font:700 12px/1 Inter,sans-serif;white-space:nowrap;cursor:pointer}.v3rw .v3rt button.st{color:#7dffc9}.v3rw .v3rt button.on{background:#f6f2ec;color:#111}.v3rw #v3rwe::placeholder{font-size:13px}.v3rp{width:100%;display:grid;gap:4px}.v3rw .v3rp>*{margin:0!important}
@media(max-width:799px){
.v3co .v3fm .two{grid-template-columns:minmax(0,1fr)!important;gap:5px!important}
.v3co .v3fm .v3l1{display:flex!important;align-items:center;gap:8px;height:42px;padding:0 0 0 12px;border:1px solid #2a3240;border-radius:12px;background:#0b0d10;box-sizing:border-box;overflow:hidden}.v3co .v3fm .v3l1:focus-within{border-color:#2ee59d}.v3co .v3l1 .v3lb{flex:none;color:#9aa4b0;font-size:.78rem}.v3co .v3l1 .v3lb em{display:none}
.v3co .v3fm .v3l1 input,.v3co .v3fm .v3l1 textarea{flex:1;min-width:0;width:auto;border:0!important;background:none!important;margin:0!important;padding:0 10px 0 2px!important;height:100%!important;min-height:0!important;box-shadow:none!important;border-radius:0!important;text-align:left}.v3co .v3fm .v3l1 textarea{padding-top:10px!important;resize:none}.v3co .v3l1 .v3tel{flex:1;min-width:0;height:100%!important;border:0;margin:0;background:none;border-radius:0}.v3co .v3l1 .v3tel i{padding:0 8px;background:none;border:0;border-left:1px solid #2a3240;font-size:16px}
.v3co .v3fm>label:nth-last-of-type(2){display:none!important}
.v3co .v3fm.v3cb{grid-template-columns:minmax(0,1.7fr) minmax(0,1fr)!important;column-gap:6px!important;grid-auto-flow:dense}.v3co .v3fm.v3cb>*{grid-column:1/-1!important}.v3co .v3fm.v3cb>.v3py{grid-column:1!important}.v3co .v3fm.v3cb>label:last-of-type{grid-column:2!important;height:auto!important;align-self:stretch}.v3co .v3fm.v3cb>label:last-of-type:focus-within{grid-column:1/-1!important;height:64px!important}.v3co .v3fm #v3cno{white-space:nowrap;overflow:hidden!important;text-overflow:ellipsis}.v3co .v3fm #v3cno:focus{white-space:normal;overflow:auto!important}.v3co .v3fm label:not(:focus-within)>#v3cno::placeholder{color:transparent}.v3co .v3fm .v3py{gap:5px}.v3co .v3fm .v3py button{padding:0 4px;font-size:.84rem;white-space:nowrap}.v3co .v3fm.v3cb>label:last-of-type{padding-left:9px!important}
}
@media(max-width:799px){
.v3co .v3geo{position:relative;display:grid;grid-template-columns:minmax(0,1fr) auto;gap:0 8px;align-items:center}.v3co .v3geo iframe{display:none}.v3co .v3geo p{grid-column:1;font-size:.76rem;line-height:1.25}.v3co .v3geo .v3gm{display:grid;place-items:center;grid-column:2;grid-row:1/3;width:44px;height:34px;border-radius:10px;border:1px solid #2a3240;background:#171c26;font-size:1.05rem;padding:0}.v3co .mp .v3geo iframe{display:block;grid-column:1/-1;height:170px;margin-top:6px}.v3co .mp>#v3slw,.v3co .mp>.v3py,.v3co .mp>label:last-of-type,.v3co .mp>.v3pn{display:none!important}.v3co .v3geo .v3gk~.v3gl{display:none}.v3co .v3geo .v3gk{padding-left:4px;text-align:left}
}
@media(max-width:799px) and (max-height:760px){
.v3co .v3fm .v3l1{height:39px}.v3co.dl .v3fm .v3l1{height:34px}.v3co.dl .v3s1r button{height:31px!important}.v3co.dl .v3fm.v3cb{gap:3px!important}
.v3ck4 .v3rv.k{display:grid;grid-template-columns:repeat(6,1fr)!important}.v3ck4 .v3rv.k div,.v3ck4 .v3rv.k div:nth-child(even) b{text-align:left!important}.v3ck4 .v3rv.k div{grid-column:span 2;order:2}.v3ck4 .v3rv.k div.h{grid-column:span 3;order:1}.v3ck4 .v3rv.k div.w{grid-column:1/-1;order:3}
.v3ck4 .v3ck{font-size:12.5px!important;line-height:1.25!important}.v3ck4 .v3rw .v3au{font-size:12.5px;line-height:1.27;padding:5px 9px}.v3ck4 .v3rw .v3au b{font-size:14px}.v3ck4 .v3rw .v3jn span{line-height:1.25!important}
}
@media(max-width:799px) and (max-height:620px){
.v3co .v3sp{margin-bottom:4px}.v3co .v3sp span{flex-direction:row;justify-content:center;font-size:0}.v3co .v3sp .on{font-size:.72rem;flex:1.6}.v3co .v3sp i{width:22px;height:22px}.v3co .v3ch{padding:4px 16px 0!important}
.v3co .v3cb{gap:4px;padding:2px 12px 4px}.v3co .v3fm .v3l1{height:36px}.v3co .v3fm .two{gap:4px!important}.v3co .v3sd button{height:30px}.v3co .v3fm .v3py button{min-height:34px;height:34px}#v3slw{gap:4px!important}.v3co .v3fm .v3l1 textarea{padding-top:8px!important}
.v3ck4 .v3ck{font-size:12px!important;padding:4px 9px}.v3ck4 .v3rw{padding:4px 7px}.v3ck4 .v3rw .v3rt button{height:30px;font-size:11.5px;padding:0 3px}.v3ck4 .v3rw input#v3rwe{min-height:32px;height:32px}.v3ck4 .v3rw:has(#v3rwe) .v3rt button{height:27px}.v3ck4 .v3rw:has(#v3rwe) .v3rp{gap:2px}.v3ck4 .v3cb:has(#v3rwe)>.v3ck{padding:2px 9px}.v3ck4 .v3cb:has(#v3rwe){gap:3px}.v3ck4 .v3rw .v3au,.v3ck4 .v3rw .v3jn span{font-size:12px!important}.v3ck4 .v3rw .v3jn{padding:4px 8px}.v3ck4 .v3rv.k div b{font-size:.8rem}.v3ck4 .v3rv.k{gap:1px 10px}.v3ck4 .v3rw>b{font-size:1rem!important}.v3ck4 .v3rw span>i{display:none}.v3ck4 .v3rw.kn>b,.v3ck4 .v3rw.kn>span{display:none}.v3ck4 .v3rw.kn .v3kgr .v3kng,.v3ck4 .v3rw.kn .v3kgr .v3knx{min-height:36px!important}.v3ck4 .v3rw.kn .v3kgr{margin-top:3px}
.v3ck4 .v3rw.kn .v3au br{display:none}.v3ck4 .v3rw.kn .v3au b{font-size:12.5px;margin-right:4px}.v3ck4 .v3cb:has(.kn)>.v3ck{padding:2px 9px}.v3ck4 .v3cb:has(.kn){gap:3px}.v3ck4 .v3rw.kn .v3kgr .v3kng{min-height:34px!important}.v3ck4 .v3rw.kn .v3au{padding:2px 9px}.v3ck4 .v3rw.kn .v3jn{padding:2px 8px}.v3ck4 .v3cb:has(.kn)>.v3rv{padding:3px 12px}
.v3co.dl:not(.v3ck4) .v3ch{display:none}.v3co.dl .v3fm{gap:3px!important;padding-top:5px}.v3co.dl .v3fm .v3bnd{padding:1px 8px}.v3co.dl .v3fm .v3l1{height:32px}.v3co.dl .v3sd{padding:2px}.v3co .v3s1r:has(button:nth-child(17)) button{height:28px!important}.v3co.dl .v3fm .v3bnd button{min-height:34px!important;height:34px!important}
}
"""
c=c.rstrip()+"\n/* I-26 (27/12/2026): Dati e Verifica in una sola videata. */\n(function(){var s=document.createElement('style');s.id='v3i26';s.textContent="+__import__('json').dumps(css)+";document.head.appendChild(s);})();\n"
open(R+'wk207.js','w').write(c);open(B+'v3.chiaro.js','w').write(c)
