# N-24 lato pagina cliente, sopra N-22. Uso: build_client.py src dst
import sys
s=open(sys.argv[1],newline='',encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
# ordine: dalla più cara, solo nella categoria principale; esauriti in fondo; al tavolo non cambia niente
r("function buildMENU(){","""/* N-24 (31/12/2026) «Da dove parte il menu»: oggi · care · prova (metà delle visite). Lo decide il locale, il server lo scrive nella pagina (MS24), così il menu nasce già nell'ordine giusto. Nessun nome di pizza qui. */
var MSV=(function(){var m=window.MS24,q=(/[?&]menu=(oggi|care)\\b/.exec(location.search)||[])[1],v='';if(TAV)return 0;if(q)return q==='care'?1:0;if(m==='care')return 1;if(m!=='prova')return 0;try{v=sessionStorage.getItem('rosso_ms')||'';}catch(_){}if(v!=='a'&&v!=='b'){v=Math.random()<.5?'a':'b';try{sessionStorage.setItem('rosso_ms',v);}catch(_){}}window.RXV='m24:'+v;return v==='b'?1:0;})();
function msSort(P){if(!MSV||TAV)return P;var k=camOrd().filter(function(c){return P.some(function(p){return p.cat===c;});})[0],at=[],l=[];P.forEach(function(p,i){if(p.cat===k){at.push(i);l.push([p,i]);}});l.sort(function(a,b){return (a[0].status==='soldout')-(b[0].status==='soldout')||b[0].price-a[0].price||a[1]-b[1];});at.forEach(function(i,n){P[i]=l[n][0];});return P;}
/* «Le più scelte» della Home resta l'elenco di prima: il prezzo non le cambia. */
function msTop(l){return MSV?l.slice().sort(function(a,b){var x=BEST.indexOf(a.name),y=BEST.indexOf(b.name);return (x<0?99:x)-(y<0?99:y);}):l;}
/* Due cambi da soli, poi fermo. Qualunque tocco lo ferma per sempre in questa visita. Chi ha chiesto meno movimento vede la prima, ferma. */
(function(){if(!MSV||matchMedia('(prefers-reduced-motion: reduce)').matches)return;try{if(sessionStorage.getItem('rosso_msf'))return;}catch(_){}var n=0,ms=0,iv,end=function(){clearInterval(iv);iv=0;try{sessionStorage.setItem('rosso_msf','1');}catch(_){}},on=function(){var s=$3('v3sh'),l=$3('v3ls');return CUR==='menu'&&!!SO&&!document.hidden&&!$3('v3door')&&!!window.__stgAuto&&!(s&&s.classList.contains('on'))&&!(l&&l.classList.contains('on'))&&!document.documentElement.classList.contains('meon');};
 iv=setInterval(function(){if(!on()){ms=0;return;}ms+=200;if(ms<2200)return;ms=0;if(!window.__stgAuto(n+1)||++n>=2)end();},200);
 ['pointerdown','touchstart','keydown','wheel'].forEach(function(e){document.addEventListener(e,function(){if(iv&&CUR==='menu'&&!$3('v3door'))end();},{capture:true,passive:true});});})();
function buildMENU(){""")
r("if(TAV)camSort(P);window.MENU=","if(TAV)camSort(P);msSort(P);window.MENU=")
r("M=(window.MENU&&MENU.products||[]).filter(function(p){return p.cat==='pz'&&p.top;}).slice(0,8)","M=msTop((window.MENU&&MENU.products||[]).filter(function(p){return p.cat==='pz'&&p.top;})).slice(0,8)")
r("window.__vAuto=CNEW&&!window.__vPick;","window.__vAuto=(CNEW||window.__msA)&&!window.__vPick;")
# il cambio automatico vale solo se il cliente è ancora sulla voce che gli abbiamo mostrato noi, nella categoria principale
r("window.__stgGo=function(id){","window.__stgAuto=function(i){if(cat!==cats[0].slug||idx!==i-1||i>=list.length||list[i].status==='soldout')return false;window.__msA=1;try{show(i,1);}finally{window.__msA=0;}return true;};\nwindow.__stgGo=function(id){")
open(sys.argv[2],'w',newline='',encoding='utf8').write(s)
