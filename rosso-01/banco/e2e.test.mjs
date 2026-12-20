// ROSSO-01 · controrevisione: Worker del sito (Miniflare) → VERO codice server di YouFive (gestore + sitePass) su PostgreSQL 16 locale.
// Nessun servizio remoto. FIVE=http://127.0.0.1:8899 (tests/local-pg/site-pass-server.ts). VARIANT=base|cand per il Worker.
import test from 'node:test';import assert from 'node:assert/strict';
import {bench} from './kit.mjs';
const V=process.env.VARIANT||'cand',FIVE=process.env.FIVE,out={};
const counts=async()=>(await fetch(FIVE+'/__counts')).json();const ctl=x=>fetch(FIVE+'/__ctl',{method:'POST',body:JSON.stringify(x)});
const delta=(a,b)=>Object.fromEntries(Object.keys(b).filter(k=>b[k]!==a[k]).map(k=>[k,b[k]-a[k]]));
test.after(()=>console.log('ESITI_E2E '+V+' '+JSON.stringify(out)));
test('sito → YouFive vero in locale',async()=>{
 const b=await bench({variant:V,five:FIVE});try{await b.pin();
  const mk=async(mode,email)=>{const r=await b.order(mode,email?{email}:{});const o=await b.row(r.j.id);await b.walk(o.id);return o;};
  // A · iscritto, ritiro: «Completato» + due «Riprova» nello stesso istante
  let c0=await counts(),o=await mk('pickup');
  await Promise.all([b.done(o.id),new Promise(r=>setTimeout(r,60)).then(()=>b.retry(o.id)),new Promise(r=>setTimeout(r,120)).then(()=>b.retry(o.id))]);await new Promise(r=>setTimeout(r,400));
  out.A_iscritto_3_clic={office:(await b.row(o.id)).pass,chiamate:b.calls.length,delta:delta(c0,await counts())};
  // B · risposta persa: YouFive accredita ma il sito non riceve la risposta → «Riprova»
  c0=await counts();o=await mk('pickup');b.calls.length=0;b.stub.dropNext=true;const r1=await b.done(o.id);const r2=await b.retry(o.id);const r3=await b.retry(o.id);
  out.B_risposta_persa={dopo_completato:r1.j.pass,dopo_riprova:r2.j.pass,terza:r3.j.pass,chiamate:b.calls.length,delta:delta(c0,await counts())};
  // C · scorta esaurita poi ripristinata
  c0=await counts();o=await mk('pickup');b.calls.length=0;await ctl({stock:0});const s1=await b.done(o.id);const mid=delta(c0,await counts());await ctl({stock:c0.stock});const s2=await b.retry(o.id);
  out.C_scorta={senza_scorta:s1.j.pass,delta_senza_scorta:mid,dopo_ripristino:s2.j.pass,delta:delta(c0,await counts())};
  // D · posta ferma, cliente iscritto
  c0=await counts();o=await mk('pickup');b.calls.length=0;await ctl({mailDown:true});const m1=await b.done(o.id);const dm=delta(c0,await counts());await ctl({mailDown:false});const m2=await b.retry(o.id);const m3=await b.retry(o.id);
  out.D_posta_ferma_iscritto={office:m1.j.pass,delta_con_posta_ferma:dm,dopo_riprova:m2.j.pass,terza:m3.j.pass,chiamate:b.calls.length,delta:delta(c0,await counts())};
  // E · posta ferma, cliente nuovo (non iscritto)
  c0=await counts();o=await mk('pickup','nuova@x.be');b.calls.length=0;await ctl({mailDown:true});const n1=await b.done(o.id);const dn=delta(c0,await counts());await ctl({mailDown:false});const n2=await b.retry(o.id);const n3=await b.retry(o.id);
  out.E_posta_ferma_nuovo={office:n1.j.pass,delta_con_posta_ferma:dn,dopo_riprova:n2.j.pass,terza:n3.j.pass,chiamate:b.calls.length,delta:delta(c0,await counts())};
  // F · base dei punti: ritiro e consegna con gli stessi prodotti
  c0=await counts();o=await mk('pickup');const p=await b.done(o.id);const cp=await counts();o=await mk('delivery');const d=await b.done(o.id);const cd=await counts();
  out.F_base_punti={ritiro:{prodotti:3050,trasporto:0,inviato:3050,office:p.j.pass,punti:cp.member_points-c0.member_points},consegna:{prodotti:3050,trasporto:300,inviato:3350,office:d.j.pass,punti:cd.member_points-cp.member_points}};
  out.totali=await counts();out.ordini_sito=(await b.rows()).length;out.host_bloccati=[...new Set(b.blocked.map(h=>h.split('/')[0]))];
  if(V==='cand'){
   assert.deepEqual(out.A_iscritto_3_clic.delta.sales,1);assert.equal(out.A_iscritto_3_clic.chiamate,1);assert.match(out.A_iscritto_3_clic.office,/^credited:\d+$/);
   assert.equal(out.B_risposta_persa.delta.sales,1);assert.equal(out.B_risposta_persa.delta.settlements,1);assert.equal(out.B_risposta_persa.chiamate,2);
   assert.equal(out.C_scorta.delta.sales,1);assert.match(out.C_scorta.dopo_ripristino,/^credited:\d+$/);
   assert.match(out.D_posta_ferma_iscritto.office,/^credited:\d+:m$/);assert.match(out.D_posta_ferma_iscritto.dopo_riprova,/^credited:\d+$/);assert.equal(out.D_posta_ferma_iscritto.delta.sales,1);assert.equal(out.D_posta_ferma_iscritto.delta.mails,1);assert.equal(out.D_posta_ferma_iscritto.chiamate,2);
   assert.match(out.E_posta_ferma_nuovo.office,/^sent:\d+:m$/);assert.match(out.E_posta_ferma_nuovo.dopo_riprova,/^sent:\d+$/);assert.equal(out.E_posta_ferma_nuovo.delta.passes,1);assert.equal(out.E_posta_ferma_nuovo.delta.mails,1);
   const t=out.totali;assert.equal(t.sales,t.payments);assert.equal(t.sales,t.settlements);assert.equal(t.pv_notices,0);
  }
 }finally{await b.stop();}});
