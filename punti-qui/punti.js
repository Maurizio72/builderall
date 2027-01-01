/* «Utiliser mes points» accanto al prezzo (parole di Maurizio, 1/1/2027: «il bottone deve essere lì dove c'è il prezzo, pulsa, deve dirmi cliccami»). Un tasto vero nel riquadro del totale; al tocco tutto succede lì, senza finestre.
   Chi è nella rete e ha punti: quanto può usare lo dice YouFive (UP). Gli altri leggono in una riga cosa manca e hanno il tasto per farlo.
   SOLO sul sito di prova, a chi non è entrato, un saldo finto per vedere come funziona: non scala niente e l'ordine parte al prezzo pieno, e la riga lo dice. */
var USP=@@T@@,USF=false,USO=false;
function usT(){return USP[L()]||USP.fr;}
function usFin(){return location.hostname==='rosso-test.rosso-group.workers.dev'&&!meIn();}
function usS(){var g=Math.round(cartSub()*100);if(TAV||TM)return null;
 if(upMine()){if(UP.er)return {k:'er'};if(UP.sig!==upSig()||UP.b)return {k:'wait'};if(UP.need)return {k:'need'};if(UP.max>0)return {k:'ok',h:ME.points,m:UP.max};return UP.min>g?{k:'low',m:UP.min}:{k:'zero'};}
 if(usFin())return g<1500?{k:'low',m:1500}:{k:'ok',h:4000,m:Math.min(4000,Math.floor(g/2)),f:1};
 return meIn()&&ME.member?ME.points>0&&!ME.down?{k:'mail'}:{k:'zero'}:{k:'join'};}
function usOn(){var s=usS();return s&&s.k==='ok'&&(s.f?USF:upOn()>0)?s.m:0;}
/* Nel totale: il prezzo vecchio barrato sopra, quello nuovo grande sotto. */
function tbPaint(){var b=$3('v3ttn'),o=$3('v3tto'),s=usS(),u=usOn(),T=totals(),p=Math.round((T.sub+T.fee)*100);if(!b)return;b.textContent=eur((p-u)/100)+' €';if(o){o.hidden=!u;o.textContent=eur(p/100)+' €';}}
function usSeen(){try{return !!sessionStorage.getItem('rosso_usv');}catch(_){return false;}}
function upPaint(){tbPaint();rwPaint();var b=$3('v3upb'),l=$3('v3usl'),t=usT(),s=usS(),u=usOn(),h='';if(!b||!l)return;b.hidden=!s;if(!s){l.hidden=true;ckFit();return;}
 b.className='v3usb'+(u?' on':'')+(!usSeen()&&!u?' pl':'');b.setAttribute('aria-pressed',u?'true':'false');b.setAttribute('aria-expanded',USO||u?'true':'false');b.innerHTML=u?'↩ '+esc(t.x):'⭐ <span>'+esc(t.b)+'</span>';
 if(u||USO&&s.k!=='ok'){var m=function(n){return rtN(n);};h=s.k==='ok'?'<span>'+esc(t.h.replace('{p}',m(s.h)).replace('{u}',m(s.m)).replace('{e}',eur(s.m/100)))+(s.f?' <i>'+esc(t.f)+'</i>':'')+'</span>':'<span>'+esc(t[s.k].replace('{m}',eur((s.m||0)/100)))+'</span>'+(s.k==='join'||s.k==='mail'?'<button type="button" id="v3usj">'+esc(s.k==='join'?t.jb:t.mb)+'</button>':'');}
 l.hidden=!h;if(l.__h!==h){l.__h=h;l.innerHTML=h;}ckFit();}
function upTap(){var s=usS();if(!s||s.k==='wait')return;try{sessionStorage.setItem('rosso_usv','1');}catch(_){}vib(10);
 if(s.k==='need'){MNEXT=function(){UP.sig='';renderCart();};MEM=ME.email;MST='code';mePost('/api/me/start',{email:ME.email,lang:L()},meSent);meOpen(true);return;}
 if(s.k==='er'){UP.sig='';UP.er=0;upLoad();upPaint();return;}
 if(s.k!=='ok'){USO=!USO;upPaint();return;}
 if(s.f){USF=!USF;if(USF)sGoal();upPaint();return;}
 UPO=!UPO;UPW=UPO;CHK=false;renderCart();}
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('#v3usj');if(!b)return;e.preventDefault();var s=usS();if(s&&s.k==='mail'){go3('carrello');CS='info';renderCart();return;}MNEXT=function(){UP.sig='';renderCart();};MNEW=false;if(MST!=='code')MST='choose';meOpen(true);});
/* Verifica in una videata: si stringe un gradino per volta finché c'è tutto, conferma compresa. Mai righe tagliate, mai scorrere. */
function ckFit(){var c=document.querySelector('#v3cart.v3ck4 .v3cb'),r,i,ok;if(!c||innerWidth>=800)return;r=c.querySelector('.v3tt .v3rv');for(i=0;i<6;i++){c.classList.remove('k1','k2','k3','k4','k5');for(var j=1;j<=i;j++)c.classList.add('k'+j);ok=c.scrollHeight<=c.clientHeight+1&&(!r||r.scrollHeight<=r.clientHeight+1);if(ok)return;}}
addEventListener('resize',function(){if(CS==='check')ckFit();});
/* I punti promessi dall'offerta, accanto al prodotto: il cliente li ritrova prima di confermare. */
function ofRow(){var k=pdOrd(),x=k&&pdPick().x;return x?'<div class="v3of"><span>⭐ '+pdF(usT().of,'',x.x)+'</span></div>':'';}
