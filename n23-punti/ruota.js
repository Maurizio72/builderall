/* N-23 (1/1/2027) La ruota nel carrello, disegnata da Maurizio alle 11:57. Al posto delle bibite suggerite: l'arco alto di una ruota vista di fronte, i prodotti in cerchi, la linguetta in alto, un piolino fra un prodotto e l'altro.
   La gira il cliente, ma NON è un sorteggio: prodotto, punti e quante ne restano li dice il server, uguali per tutti, e la ruota si ferma sempre lì. Spenta o finita: tornano le bibite. */
var PD={t:0,b:0,on:false,l:[],left:0,tira:false},PDS='',PDN=false,PDV=false;try{PDS=sessionStorage.getItem('rosso_pd')||'';PDN=!!sessionStorage.getItem('rosso_pdn');PDV=!!sessionStorage.getItem('rosso_pdv');}catch(_){}
/* p = posto in alto, in prodotti; N prodotti che si ripetono, il numero 0 è quello deciso. */
var PDW={N:14,G:13,p:5,st:'',id:null,el:null,sl:[],raf:0,lv:-1,tk:0,S:1};
function pdT(){return PDT[L()]||PDT.fr;}
function pdF(m,n,x){return esc(m).replace('{n}','<span translate="no">'+esc(n)+'</span>').replace('{x}',rtN(x)).replace('{e}',eur(x/100)+'\u00a0€');}
function pdSet(id){PDS=id;try{id?sessionStorage.setItem('rosso_pd',id):sessionStorage.removeItem('rosso_pd');}catch(_){}}
function pdLoad(){if(TM||TAV||PD.b||Date.now()-PD.t<60000)return;PD.b=1;var h=JSON.stringify([PD.on,PD.l,PD.left,PD.tira,!PD.t]);fetch('/api/order/plus',{cache:'no-store'}).then(function(r){return r.json();}).then(function(j){PD.on=!!(j&&j.ok&&j.on);PD.l=PD.on&&Array.isArray(j.l)?j.l:[];PD.left=PDN?0:+(j&&j.left)||0;PD.tira=!!(j&&j.t);}).catch(function(){PD.on=false;PD.l=[];}).then(function(){PD.b=0;PD.t=Date.now();if(h!==JSON.stringify([PD.on,PD.l,PD.left,PD.tira,false])&&CUR==='carrello'&&CS==='cart')renderCart();});}
/* Uno solo: quello preso (si conferma lì), altrimenti il primo che non è già nel carrello. Una promessa già fatta non sparisce da sola: se i posti finiscono, lo dice il server all'invio. */
function pdPick(){var a=PD.l.filter(function(x){return cItem(x.id);}),mine=PDS&&CART[PDS]?a.filter(function(x){return x.id===PDS;})[0]:null;return mine?{x:mine,got:true}:{x:PD.left>0?a.filter(function(x){return !CART[x.id];})[0]:null};}
/* Cosa si manda con l'ordine: solo l'offerta presa con il suo tasto e ancora nel carrello. */
function pdOrd(){var k=PD.on&&!TM&&!TAV?pdPick():{};return k.got?k.x.id:undefined;}
/* C'è la ruota? Finché il server non ha risposto il posto è già suo, con la ruota disegnata: niente riquadri vuoti e niente salti. */
function pdHas(){return !TM&&!TAV&&!!window.MENU&&(PD.t?PD.on&&!!pdPick().x:!!(SO&&SO.pd)&&!PDN);}
function pdImg(p){return p&&(p.mini||p.top)||'';}
/* Bibita, pizza, dolce, e da capo. Niente alcolici in vetrina finché l'avvocato non li ha visti. */
function pdItems(){var g={bi:[],pz:[],de:[]},l=[],i,k;(window.MENU&&MENU.products||[]).forEach(function(p){if(g[p.cat]&&pdImg(p)&&cItem(p.id)&&!/bi[eè]re|birr|beer|jupiler|ichnusa|peroni/i.test(p.name+' '+(p.descr||'')))g[p.cat].push(p);});
 for(i=0;l.length<PDW.N&&i<PDW.N*3;i++){k=g[['bi','pz','de'][i%3]];if(k.length)l.push(k[Math.floor(i/3)%k.length]);}return l;}
function pdSlot(e,p){var s=pdImg(p),n=p?p.name:'';e.innerHTML='<span><i>'+esc(n.slice(0,1))+'</i>'+(s?'<img src="'+s+'"'+(p.mini?' class="cold"':GLF(p)?' class="gl"':'')+' alt="">':'')+'</span>';}
function pdMake(){var e=document.createElement('div'),i,s;e.className='pdw';e.setAttribute('role','group');e.innerHTML='<div class="ar" aria-hidden="true"></div><b class="lv" aria-hidden="true"></b><div class="tx" aria-live="polite"></div>';PDW.el=e;PDW.sl=[];for(i=0;i<PDW.N;i++){s=document.createElement('div');s.className='s'+(i%2);e.firstChild.appendChild(s);PDW.sl.push(s);}PDW.pg=PDW.sl.map(function(){var u=document.createElement('u');e.firstChild.appendChild(u);return u;});
 pdHand(e);e.addEventListener('click',function(ev){var b=ev.target.closest('button');if(!b)return;if(b.hasAttribute('data-pg')){pdSpin(46);return;}var id=b.getAttribute('data-pd'),un=b.getAttribute('data-u');if(!id)return;pdSet(un?'':id);cAdd(id,un?-1:1);if(un)sPop();else{sCrystal();fun('plus_add',id);}vib(12);renderCart();});}
/* Il dito: la ruota segue la mano e, lasciata, prende la sua velocità. Un tocco solo basta. In verticale la pagina scorre come sempre. */
function pdHand(e){var on=null,ar=e.firstChild;ar.addEventListener('pointerdown',function(v){if(PDW.st!=='idle'||!PDW.id)return;on={x:v.clientX,p:PDW.p,l:[[v.timeStamp,v.clientX]],m:0};try{ar.setPointerCapture(v.pointerId);}catch(_){}});
 ar.addEventListener('pointermove',function(v){if(!on)return;var d=v.clientX-on.x;on.m=Math.max(on.m,Math.abs(d));on.l.push([v.timeStamp,v.clientX]);if(on.l.length>6)on.l.shift();pdGo(on.p-d/(82*PDW.S));});
 var up=function(v){if(!on)return;var l=on.l,a=l[0],b=l[l.length-1],q=b[0]>a[0]?-(b[1]-a[1])/(82*PDW.S)/(b[0]-a[0])*1000:0,m=on.m;on=null;if(v.type==='pointercancel'&&m<12)return;pdSpin(m<8?46:(q||-(b[1]-a[1])||1));};ar.addEventListener('pointerup',up);ar.addEventListener('pointercancel',up);}
/* Un «tic» a ogni piolino: fitto quando corre, rado quando rallenta, perché lo fa il piolino e non un orologio. */
function pdTic(f){if(!SND||!AX)return;var t=AX.currentTime;if(t-PDW.tk<.022)return;PDW.tk=t;osc(2100,900,.018,.1+.1*f,.001,.03,t);noise('highpass',2600,0,.09+.08*f,.014,t);}
function pdGo(p,lev){var o=Math.floor(PDW.p+.5),n=Math.floor(p+.5),s=p>PDW.p?1:p<PDW.p?-1:0,q=s>0?p+.5-n:n+1-p-.5;if(o!==n){pdTic(Math.min(1,Math.abs(p-PDW.p)*3));}PDW.p=p;pdPaint(lev!=null?lev:s*26*Math.max(0,1-q/.4));}
function pdPaint(lev){var w=PDW,R=358*w.S,i,d,a,e;for(i=0;i<w.N;i++){d=((i-w.p)%w.N+w.N*1.5)%w.N-w.N/2;a=d*w.G;e=w.sl[i];if(Math.abs(a)>37){if(e.style.display!=='none')e.style.display=w.pg[i].style.display='none';continue;}e.style.display=w.pg[i].style.display='';w.pg[i].style.transform='rotate('+(a-w.G/2).toFixed(2)+'deg) translateY('+(-397*w.S).toFixed(1)+'px)';e.style.transform='rotate('+a.toFixed(2)+'deg) translateY('+(-R).toFixed(1)+'px)';e.lastChild.style.transform='scale('+(1+.3*Math.max(0,1-Math.abs(d))).toFixed(3)+')';}
 w.el.children[1].style.transform='rotate('+(lev||0).toFixed(1)+'deg)';}
/* Corre, rallenta, supera appena il prodotto, il piolino la rimanda e dondola finché si posa. */
function pdSpin(v){var w=PDW;if(w.st!=='idle'||!w.id)return;aInit();w.st='spin';pdText();var s=v<0?-1:1,V=Math.max(30,Math.min(62,Math.abs(v))),p0=w.p,F=Math.round((p0+s*V*1.35)/w.N)*w.N;if((F-p0)*s<w.N*1.5)F+=s*w.N;var E=F+s*.42,T=3*Math.abs(E-p0)/V*1000,t0=0;
 (function f(t){if(w.st!=='spin')return;t0=t0||t;var u=t-t0,x;if(u<T)pdGo(p0+(E-p0)*(1-Math.pow(1-u/T,3)));else{x=(u-T)/1000;if(x>(w.z===2?2.1:1.5)){w.p=0;pdEnd();return;}x=s*.42*Math.exp(-2.9*x)*Math.cos(10*x);w.p=F+x;pdPaint(x/.42*24);}requestAnimationFrame(f);})(performance.now());}
function pdEnd(){PDW.st='done';PDW.p=0;PDV=true;try{sessionStorage.setItem('rosso_pdv','1');}catch(_){}pdPaint(0);pdTic(1);vib(14);pdText();}
/* Sotto la ruota c'è sempre lo stesso spazio: prima il tasto per girarla, poi il prodotto con i suoi punti, poi la conferma. */
function pdText(){var w=PDW,e=w.el,t=pdT(),k=PD.t?pdPick():{},x=k.x,c=x&&cItem(x.id),b=e.children[2],h;e.className='pdw z'+w.z+' '+w.st+(k.got?' got':'');e.setAttribute('aria-label',t.t);
 if(w.st==='done'&&c){if(!k.got)setTimeout(function(){fun('plus_view',x.id);},0);h='<b>'+(k.got?'✓ ':'')+'<span translate="no">'+esc(c.n)+'</span></b><span>'+(k.got?pdF(t.k,c.n,x.x):eur(c.p)+'\u00a0€ · '+pdF(t.g,c.n,x.x))+'</span>'+(k.got&&PD.tira?'<small>'+esc(t.w)+'</small>':'')+'<button type="button" data-pd="'+x.id+'"'+(k.got?' data-u="1"':'')+'>'+esc(k.got?t.u:t.b)+'</button>';}
 else h='<b>'+esc(t.t)+'</b><span>'+(x?esc((PD.left===1?t.r1:t.r).replace('{r}',PD.left))+' · '+esc(t.lg):'\u00a0')+'</span><button type="button" data-pg="1"'+(w.st==='idle'&&x?'':' disabled')+'>'+esc(t.h)+'</button>';
 if(b.innerHTML!==h)b.innerHTML=h;var n=b.firstChild,f=17;n.style.fontSize='';while(n.scrollWidth>n.clientWidth+1&&f>11){f--;n.style.fontSize=f+'px';}}
/* La ruota è un pezzo solo che resta: il carrello si ridisegna attorno e lei non si ferma e non lampeggia. */
function pdMount(){var h=$3('v3pdh'),w=PDW,k,id,l,i;if(!h){if(w.st==='spin'){w.st='idle';}return;}if(!w.el)pdMake();k=PD.t?pdPick():{};id=k.x?k.x.id:'';
 if(w.ln!==(window.MENU&&MENU.products)){w.ln=MENU.products;l=pdItems();if(!l.length)l=MENU.products.slice(0,w.N);for(i=0;i<w.N;i++)pdSlot(w.sl[i],l[i%l.length]);w.id=null;}
 if(id&&w.id!==id){w.id=id;pdSlot(w.sl[0],prodOf(id));if(w.st==='spin')w.st='idle';}
 if(w.st!=='spin'){w.st=id&&(k.got||PDV||matchMedia('(prefers-reduced-motion: reduce)').matches)?'done':'idle';w.p=w.st==='done'?0:(w.p||5);if(w.st==='done'&&!PDV)pdEnd();}
 h.appendChild(w.el);pdSize(h,k.got);pdPaint(0);pdText();}
addEventListener('resize',function(){if($3('v3pdh')&&PDW.el){pdMount();}});
/* Ogni riga del carrello si vede intera: prima la ruota si stringe, poi le righe, poi la ruota resta una striscia. Si conta anche la riga che nascerà con «Aggiungi», così il riquadro non cambia quando la si tocca. */
function pdSize(h,got){var w=PDW,c=document.querySelector('#v3cart .v3cl'),W=Math.min(460,h.clientWidth||360),q,i,nd,fr,o,H;w.S=Math.min(1.15,W/360);if(!c)return;var ky=[W,innerHeight,L(),Object.keys(CART).filter(function(x){return x!==w.id;}).join()].join('|');if(w.ky===ky){o=Math.max(c.className.indexOf(' d2')>0?2:c.className.indexOf(' d1')>0?1:0,w.o);c.className='v3cb v3cl'+(o?' d'+o:'');h.style.height=w.H+'px';return;}h.style.height='0px';var d0=c.className.indexOf(' d2')>0?2:c.className.indexOf(' d1')>0?1:0,T=[[0,d0],[1,d0],[1,1],[1,2],[2,2]],A=[196*w.S,Math.max(146,160*w.S),0];
 for(i=0;i<T.length;i++){o=Math.max(d0,T[i][1]);c.className='v3cb v3cl'+(o?' d'+o:'');q=c.querySelector('.v3li3');nd=[].reduce.call(c.children,function(a,x){return a+x.offsetHeight+6;},12)+(got||!q?0:Math.max(q.offsetHeight,o===2?38:o?46:58)+6);fr=c.clientHeight-nd;H=A[T[i][0]];if(T[i][0]===2)H=Math.max(72,Math.min(100,fr));if(H<=fr)break;}
 i=Math.min(i,T.length-1);w.z=T[i][0];w.ky=ky;w.o=o;w.H=Math.round(H);h.style.height=w.H+'px';w.el.style.setProperty('--s',w.S);}
/* A ordine inviato: cosa si è preso; a ordine finito, cosa è arrivato. Con i punti veri lo dice solo YouFive. */
function pdDone(s){var x=LAST&&LAST.plus,t=pdT(),o=LAST&&LAST.po;if(!x||s==='refused'||s==='cancelled'||o==='closed')return '';return '<p class="v3pdd" role="status">⭐ '+pdF(s==='done'&&(x.f?o==='paid':LAST.pe&&LAST.pe.s===2)?t.ok:s==='done'&&o==='stock'?t.sk:t.d,x.n,x.x)+'</p>';}
