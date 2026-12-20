// ROSSO-01 · controrevisione: prove sul Worker con YouFive SIMULATO. VARIANT=base|cand (prima/dopo).
import test from 'node:test';import assert from 'node:assert/strict';
import {bench} from './kit.mjs';
const V=process.env.VARIANT||'cand',out={};const note=(k,v)=>{out[k]=v;};
test.after(()=>console.log('ESITI '+V+' '+JSON.stringify(out)));
test('1 · due/cinque invii contemporanei della stessa conferma → un solo ordine, riferimento stabile; nuovo acquisto volontario possibile',async()=>{
 const b=await bench({variant:V});try{
  const same=b.body('pickup',{rk:'aaaaaaaaaaaaaaaaaaaaaaaa'});
  const rs=await Promise.all(Array.from({length:5},()=>b.J('/api/order',same)));
  const all=await b.rows();note('ordini_da_5_invii_contemporanei',all.length);note('codici_distinti',new Set(rs.filter(r=>r.j.ok).map(r=>r.j.code)).size);note('risposte_ok',rs.filter(r=>r.j.ok).length);
  const again=await b.J('/api/order',same);note('reinvio_stessa_conferma',again.j.ok?'stesso ordine '+(again.j.code===all[0].code):'rifiutato:'+again.j.reason);
  const neu=await b.J('/api/order',{...same,rk:'bbbbbbbbbbbbbbbbbbbbbbbb'});note('nuovo_acquisto_volontario',neu.j.ok?'accettato':'rifiutato:'+neu.j.reason);
  const changed=await b.J('/api/order',{...same,items:[{id:same.items[0].id,q:3}]});note('stesso_riferimento_dati_diversi',changed.j.ok?'accettato':'rifiutato:'+changed.j.reason);
  if(V==='cand'){assert.equal(all.length,1);assert.equal(rs.filter(r=>r.j.ok).length,5);assert.equal(new Set(rs.map(r=>r.j.id)).size,1);assert.equal(again.j.id,all[0].id);assert.equal(neu.j.ok,true);assert.equal((await b.rows()).length,2);assert.equal(changed.j.reason,'dup');}
 }finally{await b.stop();}});
test('2 · sei clienti diversi nello stesso istante → numeri e codici tutti diversi',async()=>{
 const b=await bench({variant:V});try{
  const rs=await Promise.all(Array.from({length:6},(_,i)=>b.J('/api/order',b.body('pickup',{rk:('c'+i).repeat(12)}))));
  const all=await b.rows();note('sei_clienti_ordini',all.length);note('sei_clienti_codici_distinti',new Set(all.map(r=>r.code)).size);note('sei_clienti_numeri_distinti',new Set(all.map(r=>r.num)).size);
  if(V==='cand'){assert.equal(all.length,6);assert.equal(new Set(all.map(r=>r.code)).size,6);assert.equal(new Set(all.map(r=>r.num)).size,6);assert.ok(rs.every(r=>r.j.ok));}
 }finally{await b.stop();}});
test('3 · Office: «Completato» e due «Riprova» in parallelo → una sola chiamata; errore tardivo dopo un successo non lo cancella',async()=>{
 const b=await bench({variant:V});try{await b.pin();
  await b.order('pickup');let o=(await b.rows())[0];await b.walk(o.id);
  b.stub.queue=[{mode:'credited',delay:600}];
  const rs=await Promise.all([b.done(o.id),new Promise(r=>setTimeout(r,120)).then(()=>b.retry(o.id)),new Promise(r=>setTimeout(r,200)).then(()=>b.retry(o.id))]);
  note('chiamate_con_3_clic_paralleli',b.calls.length);note('risposte_ai_3_clic',rs.map(r=>r.j&&r.j.pass));note('esito_dopo_3_clic',(await b.row(o.id)).pass);
  if(V==='cand'){assert.equal(b.calls.length,1);assert.equal((await b.row(o.id)).pass,'credited:122');}
  // Errore tardivo: la prima chiamata (lenta, finirà in errore) è ancora in corso quando il blocco scade e una seconda riesce.
  await b.order('pickup');o=(await b.rows())[1];await b.walk(o.id);await (await b.db()).prepare("UPDATE site_orders SET status='done' WHERE id=?1").bind(o.id).run();
  b.calls.length=0;b.stub.queue=[{mode:'503',delay:1200},{mode:'credited'}];
  const slow=b.retry(o.id);await new Promise(r=>setTimeout(r,250));
  try{await (await b.db()).prepare('UPDATE site_orders SET passts=NULL WHERE id=?1').bind(o.id).run();}catch(e){}
  const fast=await b.retry(o.id);note('seconda_chiamata_riuscita',fast.j.pass);await slow;
  note('errore_tardivo_dopo_successo',(await b.row(o.id)).pass);note('errore_tardivo_chiamate',b.calls.length);
  if(V==='cand')assert.equal((await b.row(o.id)).pass,'credited:122');
  // Risposta «already» dopo un «credited» acquisito con mail in sospeso: resta «credited».
  await b.order('pickup');o=(await b.rows())[2];await b.walk(o.id);b.stub.queue=[{mode:'credited',mail:'pending'},{mode:'already',mail:'pending'},{mode:'already'}];
  await b.done(o.id);await b.retry(o.id);const mid=(await b.row(o.id)).pass;await b.retry(o.id);note('credited_poi_already',mid+' → '+(await b.row(o.id)).pass);
  if(V==='cand'){assert.equal(mid,'credited:122:m');assert.equal((await b.row(o.id)).pass,'credited:122');}
 }finally{await b.stop();}});
test('4 · email guasta: iscritto e nuovo cliente → Office lo dice, «Riprova» rimanda solo la mail',async()=>{
 const b=await bench({variant:V});try{await b.pin();
  await b.order('pickup');let o=(await b.rows())[0];await b.walk(o.id);
  b.stub.queue=[{mode:'credited',mail:'pending'}];let r=await b.done(o.id);note('iscritto_mail_guasta_office',r.j.pass);
  b.stub.queue=[{mode:'already',sentNow:true}];r=await b.retry(o.id);note('iscritto_dopo_riprova',r.j.pass);const n1=b.calls.length;await b.retry(o.id);note('iscritto_chiamate_totali',b.calls.length);
  if(V==='cand'){assert.equal(n1,2);assert.equal(b.calls.length,2);assert.equal((await b.row(o.id)).pass,'credited:122');}
  await b.order('pickup');o=(await b.rows())[1];await b.walk(o.id);b.calls.length=0;
  b.stub.queue=[{mode:'sent',points:50,mail:'pending'}];r=await b.done(o.id);note('nuovo_mail_guasta_office',r.j.pass);
  b.stub.queue=[{mode:'sent',points:50}];r=await b.retry(o.id);note('nuovo_dopo_riprova',r.j.pass);note('nuovo_chiamate_totali',b.calls.length);
  if(V==='cand'){assert.equal((await b.row(o.id)).pass,'sent:50');assert.equal(b.calls.length,2);}
  assert.equal((await b.rows()).length,2,'nessun ordine ripetuto');
 }finally{await b.stop();}});
test('5 · isolamento: configurazione mancante o reale → nessun invio',async()=>{
 let b=await bench({variant:V,secret:''});try{await b.pin();await b.order('pickup');const o=(await b.rows())[0];await b.walk(o.id);const r=await b.done(o.id);
  note('senza_chiave',r.j.pass+' · chiamate '+b.calls.length);assert.equal(b.calls.length,0);assert.equal(r.j.pass,'err:off');}finally{await b.stop();}
 b=await bench({variant:V,passUrl:''});try{await b.pin();await b.order('pickup');const o=(await b.rows())[0];await b.walk(o.id);const r=await b.done(o.id);
  note('indirizzo_reale_predefinito',r.j.pass+' · stub '+b.calls.length+' · bloccati '+JSON.stringify([...new Set(b.blocked.filter(h=>/vercel|fivex5/.test(h)).map(h=>h.split('/')[0].replace(/^five-staging.*/,'five-staging…vercel.app')))]));
  assert.equal(b.calls.length,0);assert.match(r.j.pass,/^err:/);}finally{await b.stop();}
 b=await bench({variant:V});try{const T='https://rosso-test.rosso-group.workers.dev';await b.pin(T);
  await b.J('/api/order',b.body('pickup'),T);const o=(await b.rows(1))[0];await b.walk(o.id,T);const r=await b.done(o.id,T);
  note('sito_di_prova_con_chiave_reale_presente',r.j.pass+' · chiamate '+b.calls.length+' · riferimento '+(b.calls[0]?b.calls[0].body.orderRef.slice(0,2):'-'));
  if(V==='cand'){assert.equal(b.calls.length,0);assert.equal(r.j.pass,'err:prova');}}finally{await b.stop();}});
test('6 · base dei punti inviata a YouFive: prodotti, trasporto, totale',async()=>{
 const b=await bench({variant:V});try{await b.pin();await b.order('pickup');await b.order('delivery');
  for(const o of await b.rows()){await b.walk(o.id);await b.done(o.id);}
  const rs=await b.rows();note('base_punti',rs.map((o,i)=>({modalita:i?'consegna':'ritiro',prodotti:Math.round(o.sub*100),trasporto:Math.round(o.fee*100),inviato_a_youfive:b.calls[i].body.grossMinor})));
  assert.deepEqual(b.calls.map(c=>c.body.grossMinor),V==='cand'?[3050,3050]:[3050,3350]);
 }finally{await b.stop();}});
