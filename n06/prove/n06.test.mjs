// N-06: Office → YouFive vero (schema vero) → menu del sito, ordine, app, e ritorno. Serve five_n.ts su 8985.
import test from 'node:test';import assert from 'node:assert/strict';import {bench} from './kit.mjs';import {randomUUID} from 'node:crypto';
const U='http://127.0.0.1:8985',five=(p,b)=>fetch(U+'/'+p,{method:'POST',body:typeof b==='string'?b:JSON.stringify(b)}).then(r=>r.json());
const b=await bench({variant:'n06'});test.after(()=>b.stop());b.stub.n06=U;await (await b.kv()).put('fv_menu_live','1');await b.pin();await b.O('setadmin',{newpin:'97531246'});
await five('sql',"UPDATE shop_catalog_item SET is_available=true,sold_out_date=NULL,paused_until=NULL");
const M=async()=>(await b.J('/api/order/menu')).j.cat.map(c=>c.n),set=(id,command,x={})=>b.O('soitem',{id,command,rid:randomUUID(),...x}),list=async()=>(await b.O('soitem',{})).j;
let L=await list();const id=n=>L.items.find(x=>x.name===n).id;await M();
test('elenco e comandi: dall’Office sparisce subito dal sito, dall’app torna',async()=>{
 assert.equal(L.ready,true);assert.ok(L.items.length>40);assert.ok((await M()).includes('Margherita'));
 const r=await set(id('Margherita'),'pause',{until:'manual'});assert.equal(r.j.ok,true);assert.equal(r.j.item.state,'paused');assert.ok(!(await M()).includes('Margherita'),'subito, senza aspettare 45 secondi');
 assert.ok((await five('app',{})).items.find(i=>i.id===id('Margherita')).paused,'l’app la vede in pausa');
 await five('app',{itemId:id('Margherita'),patch:{command:'resume'}});assert.equal((await list()).items.find(x=>x.name==='Margherita').state,'available','l’Office vede ciò che ha fatto l’app');
 await (await b.db()).prepare("UPDATE site_mark SET ts=?1").bind(Date.now()+10).run();await new Promise(r=>setTimeout(r,30));assert.ok((await M()).includes('Margherita'),'tornata sul sito');
 assert.equal((await set(id('Diavola'),'hide')).j.item.state,'hidden');assert.ok(!(await M()).includes('Diavola'));assert.equal((await set(id('Diavola'),'resume')).j.item.state,'available');assert.ok((await M()).includes('Diavola'));
});
test('ordine con una voce fermata dall’app un attimo prima: respinto con il nome, niente registrato',async()=>{
 await M();const n=(await b.rows()).length,log=b.stub.n06log.length;await five('app',{itemId:id('Diavola'),patch:{command:'pause',until:'tomorrow'}});
 const o=await b.order('pickup');assert.deepEqual([o.j.ok,o.j.reason,o.j.names],[false,'gone',['Diavola']],JSON.stringify(o.j));assert.equal((await b.rows()).length,n);assert.ok(!b.stub.n06log.slice(log).some(x=>x[0]==='site-order'));
 const p=await b.order('pickup',{items:[{id:b.menu.cat.find(x=>x.n==='Diavola').id,q:1,b:'Diavola'}]});assert.deepEqual([p.j.reason,p.j.names],['gone',['Diavola']],'anche quando il menu è già aggiornato');
 await five('app',{itemId:id('Diavola'),patch:{command:'resume'}});assert.equal((await b.order('pickup')).j.ok,true);
});
test('controllo senza risposta: l’ordine parte, YouFive lo respinge e il cliente vede «rifiutato»',async()=>{
 assert.ok((await M()).includes('Diavola')); await five('app',{itemId:id('Diavola'),patch:{command:'pause',until:'manual'}});await five('sql',"UPDATE shop_catalog_item SET updated_at=now()-interval '1 minute' WHERE name='Diavola'");b.stub.nocheck=1;
 // il server del sito ha ancora il menu di prima
 const o=await b.order('pickup');b.stub.nocheck=0;assert.equal(o.j.ok,true,JSON.stringify(o.j));
 for(let i=0;i<40&&(await b.row(o.j.id)).status==='pending';i++)await new Promise(r=>setTimeout(r,100));assert.equal((await b.row(o.j.id)).status,'refused');assert.equal((await five('sql',`SELECT count(*)::int n FROM shop_site_order WHERE site_order_id='${o.j.id}'`))[0].n,0);
 await five('app',{itemId:id('Diavola'),patch:{command:'resume'}});
});
test('YouFive giù o vecchio: l’Office lo dice e niente cambia; il cliente ordina con l’ultimo menu',async()=>{
 await (await b.db()).prepare('UPDATE site_mark SET ts=?1').bind(Date.now()+5).run();await new Promise(r=>setTimeout(r,20));assert.ok((await M()).includes('Diavola'));b.stub.n06='giu';assert.deepEqual((await set(id('Margherita'),'hide')).j,{ok:false,reason:'five'});assert.equal((await b.order('pickup')).j.ok,true);b.stub.n06=null;b.stub.n06=U;
 assert.equal((await b.O('soitem',{id:'x',command:'hide',rid:'no'})).j.reason,'bad');assert.equal((await set(id('Margherita'),'pause',{until:'00:00'})).j.reason,'past');assert.equal((await set('inventata','hide')).j.reason,'nf');
 assert.equal((await b.J('/api/banco/soitem',{pin:'111111',id:id('Margherita'),command:'hide',rid:randomUUID()})).j.reason,'pin');
});
test('chi legge soltanto non può fermare niente',async()=>{const sa=await b.O('setanalyst',{pin:'97531246',newpin:'555555'});assert.equal(sa.j.ok,true,JSON.stringify(sa.j));assert.equal((await b.O('soitem',{pin:'555555'})).j.ok,true);assert.equal((await b.O('soitem',{pin:'555555',id:id('Margherita'),command:'hide',rid:randomUUID()})).j.reason,'sola_lettura');});
