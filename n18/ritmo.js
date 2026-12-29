/* Orario vivo (N-18, 29/12/2026, Maurizio): a che ritmo va la cucina e quando arriva davvero ogni ordine. Calcolo puro e uguale per tutti i locali: niente rete, niente nomi, i numeri stanno in RV0. Tempi in millisecondi. */
const RV0={prep:20,cook:12,trip:10,hall:[0,15,30],hallMin:60,pizza:1.5,gap:2,wait:5,band:15,first:7,ask:30,forget:90};
/* L: ordini di oggi {id,ts,due,b(minuti di ritardo già contati nell'ora promessa),mode,st,n(pizze),h:{ready,delivering,done}} · hall {l:0|1|2,ts}. Torna l'ora stimata di ogni ordine aperto (e) e i minuti di ritardo della cucina (lag).
   «In preparazione» non entra nel calcolo: la sera del 28/12 è stato premuto anche sei secondi prima della partenza. Conta solo quando un ordine esce davvero. */
function rvCalc(L,now,hall,C){C={...RV0,...C};const M=6e4,hl=hall&&now-hall.ts<C.hallMin*M?hall.l|0:0,H=C.hall[hl]||0,trip=o=>o.mode==='delivery'?C.trip*M:0,
  X=L.map(o=>({...o,x:o.due-trip(o),e:o.mode==='delivery'?o.h.delivering||o.h.done||0:o.h.ready||o.h.done||0})),left=X.filter(o=>o.e&&o.e<=now),open=X.filter(o=>!['done','refused','cancelled'].includes(o.st)).sort((a,b)=>a.x-b.x||a.ts-b.ts);
 /* Un ordine passato da più di 90 minuti, o già superato da due ordini che venivano dopo, è un bottone dimenticato: non rallenta gli altri. */
 const lost=o=>!o.e&&(now-o.x>C.forget*M||now>o.x&&left.filter(z=>z.x>o.x&&z.e>o.x).length>1);
 const last=left.filter(o=>now-o.e<40*M).sort((a,b)=>b.e-a.e).slice(0,3).map(o=>Math.max(0,o.e-o.x)/M).sort((a,b)=>a-b),seen=last.length?last[last.length>>1]:0,
  late=Math.max(0,...open.filter(o=>!o.e&&!lost(o)&&o.st!=='pending').map(o=>(now-o.x)/M)),lag=Math.min(C.forget,Math.max(seen,late,H)),e={};let prev=0;
 for(const o of open){if(lost(o))continue;let t;if(o.e)t=o.e;else if(o.st==='ready')t=now+C.wait*M;
  else{const over=(now-o.x)/M,fade=Math.min(1,Math.max(0,(80+over)/60));t=Math.max(o.x+(over<0?Math.max(0,lag-(o.b||0))*fade*M:0),o.ts+C.cook*M,over>=0?now+Math.max(C.wait,over/2)*M:0,prev?prev+Math.max(C.gap,C.pizza*o.n)*M:0);prev=t;}
  e[o.id]=t+trip(o);}
 return {e,lag:Math.round(lag),hall:hl};}
/* Quanto aspetta chi ordina adesso «prima possibile»: si mette in coda un ordine finto. Mai meno del tempo normale. */
function rvNew(L,now,hall,C){C={...RV0,...C};const f=mode=>{const d=C.prep+(mode==='delivery'?C.trip:0),r=rvCalc(L.concat({id:'_',ts:now,due:now+d*6e4,mode,st:'confirmed',n:2,h:{}}),now,hall,C),w=(r.e._-now)/6e4;return w<=d+5?d:Math.ceil(w/5)*5;};return {p:f('pickup'),d:f('delivery')};}
/* Cosa si dice al cliente. s = {due,sh(ora mostrata),ts(ultimo cambio),n(cambi),ok(ritardo approvato, minuti)}, out = l'ordine è già partito.
   Fino a 7 minuti di ritardo non si annuncia. Il ritardo si dice a fasce di 15 minuti, così l'ora cambia poche volte. Finché è in cucina l'ora non torna mai indietro: niente su e giù. Partito l'ordine si dice l'ora precisa, anche prima. Oltre 30 minuti decide il locale. */
function rvSay(s,e,now,out,C){C={...RV0,...C};const M=6e4,late=(e-s.due)/M,t=late<=C.first?s.due:out?Math.ceil(e/3e5)*3e5:s.due+Math.max(1,Math.ceil((late-3)/C.band))*C.band*M,d=(t-s.sh)/M;
 if(!out&&d>0&&(t-s.due)/M>Math.max(C.ask,s.ok||0))return {...s,ask:t};if(out?d<5&&d>-10:d<=0)return {...s,ask:0};return {...s,sh:t,ts:now,n:(s.n||0)+1,ask:0};}
