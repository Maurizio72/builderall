// ROSSO-02 · sito (Worker candidato) → VERO codice server di YouFive in locale (PostgreSQL 16): stima = accredito, mail con lo sconto in primo piano.
import test from 'node:test';import assert from 'node:assert/strict';
import {bench} from './kit.mjs';
const FIVE=process.env.FIVE,out={};const counts=async()=>(await fetch(FIVE+'/__counts')).json();const mails=async()=>(await fetch(FIVE+'/__mails')).json();
const delta=(a,b)=>Object.fromEntries(Object.keys(b).filter(k=>b[k]!==a[k]).map(k=>[k,b[k]-a[k]]));
test.after(()=>console.log('ESITI_R02_E2E '+JSON.stringify(out)));
test('stima del riepilogo = punti accreditati; iscritto, nuovo, non interessato, consegna',async()=>{
 const b=await bench({variant:'cand',five:FIVE});try{await b.pin();
  const items=b.body('pickup').items;let c0=await counts();
  const q=(await b.J('/api/order/quote',{items})).j;out.stima=q;assert.equal(q.ok,true);assert.deepEqual(delta(c0,await counts()),{},'la stima non scrive nulla in YouFive');
  // iscritto che aderisce (ritiro)
  let r=await b.order('pickup',{pts:true});await b.walk(r.j.id);let d=await b.done(r.j.id);let c1=await counts();
  out.iscritto={office:d.j.pass,delta:delta(c0,c1)};assert.equal(d.j.pass,'credited:'+q.points);assert.equal(c1.member_points-c0.member_points,q.points,'accreditato = mostrato');
  // stessa spesa in consegna: stessa stima, stessi punti
  const qd=(await b.J('/api/order/quote',{items,mode:'delivery'})).j;r=await b.order('delivery',{pts:true});await b.walk(r.j.id);d=await b.done(r.j.id);const c2=await counts();
  out.consegna={stima:qd.points,office:d.j.pass,punti:c2.member_points-c1.member_points};assert.equal(c2.member_points-c1.member_points,q.points);
  // cliente nuovo che aderisce
  r=await b.order('pickup',{pts:true,email:'nuova@x.be'});await b.walk(r.j.id);d=await b.done(r.j.id);const c3=await counts();
  out.nuovo={office:d.j.pass,delta:delta(c2,c3)};assert.equal(d.j.pass,'sent:'+q.points);
  // cliente non interessato (email come recapito, nessuna adesione)
  b.calls.length=0;r=await b.order('pickup',{pts:false,email:'altra@x.be'});await b.walk(r.j.id);d=await b.done(r.j.id);const c4=await counts();
  out.non_interessato={office:d.j.pass??null,chiamate:b.calls.length,delta:delta(c3,c4)};assert.equal(b.calls.length,0);assert.deepEqual(delta(c3,c4),{});
  out.oggetti_mail=(await mails()).slice(-3);
 }finally{await b.stop();}});
