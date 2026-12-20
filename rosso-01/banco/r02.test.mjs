// ROSSO-02 · stima per il riepilogo e adesione esplicita, sul Worker candidato con YouFive SIMULATO.
import test from 'node:test';import assert from 'node:assert/strict';
import {bench} from './kit.mjs';
const out={};test.after(()=>console.log('ESITI_R02 '+JSON.stringify(out)));
test('stima: solo prodotti, nessun dato del cliente, e il sito regge se YouFive non risponde',async()=>{
 const b1=await bench({variant:'cand'});try{const b=b1;
  const items=b.body('pickup').items;
  const q=await b.J('/api/order/quote',{items,mode:'delivery',name:'Cliente Finto',email:'laura@x.be',phone:'470000001'});
  out.stima=q.j;out.inviato_a_youfive=b.quotes[0].body;
  assert.deepEqual(q.j,{ok:true,points:122,eur:1.22,days:30});assert.deepEqual(b.quotes[0].body,{grossMinor:3050},'solo l’importo dei prodotti: né consegna né dati del cliente');
  await b.J('/api/order/quote',{items});assert.equal(b.quotes.length,1,'stessa cifra entro un minuto: nessuna seconda chiamata');
  for(const m of ['503','off']){b.stub.quote=m;const r=await b.J('/api/order/quote',{items:[{id:items[0].id,q:m==='503'?2:3}]});out['youfive_'+m]=r.j;assert.equal(r.j.ok,false);}
  b.stub.quote='hang';const t0=Date.now();const h=await b.J('/api/order/quote',{items:[{id:items[0].id,q:4}]});out.youfive_lento={risposta:h.j,ms:Date.now()-t0};assert.equal(h.j.ok,false);assert.ok(Date.now()-t0<3500);
  assert.equal((await b.J('/api/order/quote',{items:[]})).j.ok,false);
 }finally{await b1.stop();}
 const b2=await bench({variant:'cand',secret:''});try{const r=await b2.J('/api/order/quote',{items:b2.body('pickup').items});out.senza_chiave={risposta:r.j,chiamate:b2.quotes.length};assert.equal(r.j.ok,false);assert.equal(b2.quotes.length,0);}finally{await b2.stop();}
 const b3=await bench({variant:'cand'});try{const T='https://rosso-test.rosso-group.workers.dev';const r=await b3.J('/api/order/quote',{items:b3.body('pickup').items},T);out.sito_di_prova={risposta:r.j,chiamate:b3.quotes.length};assert.equal(r.j.ok,false);assert.equal(b3.quotes.length,0);}finally{await b3.stop();}
});
test('adesione esplicita: il Pass parte solo per chi ha scelto i punti',async()=>{
 const b=await bench({variant:'cand'});try{await b.pin();
  const cases={aderisce:{pts:true},solo_email:{pts:false},client_vecchio:{pts:undefined},aderisce_senza_email:{pts:true,email:''},rifiutato:{pts:true}};
  for(const [k,x] of Object.entries(cases)){b.calls.length=0;const body=b.body('pickup',x);if(x.pts===undefined)delete body.pts;const r=await b.J('/api/order',body);const id=r.j.id;
   if(k==='rifiutato'){await b.O('siteorder',{id,status:'refused'});}else{await b.walk(id);await b.done(id);}
   const o=await b.row(id);out[k]={adesione_salvata:o.pts,stato:o.status,chiamate_youfive:b.calls.length,office:o.pass};}
  assert.deepEqual(out.aderisce,{adesione_salvata:1,stato:'done',chiamate_youfive:1,office:'credited:122'});
  for(const k of ['solo_email','client_vecchio','aderisce_senza_email','rifiutato']){assert.equal(out[k].chiamate_youfive,0,k);assert.equal(out[k].office,null,k);}
  assert.equal(out.aderisce_senza_email.adesione_salvata,0);assert.equal(out.rifiutato.adesione_salvata,1);
 }finally{await b.stop();}});
