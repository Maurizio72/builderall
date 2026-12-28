# N-15 (29/12/2026): Pagina dentro un portfolio aziendale. Uso: build_n15.py src dst. Solo worker.
import sys
s=open(sys.argv[1],newline='').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
r("async function socLink(env,tok){","""/* me/accounts tace le Pagine di un portfolio aziendale: gli id spuntati nella finestra di Meta stanno nel controllo della chiave, e ogni Pagina si legge dal suo id. Nessun permesso in più. */
async function socPick(env,tok){const r=await socMeta(env.META_APP_ID+'|'+env.META_APP_SECRET,'debug_token?input_token='+encodeURIComponent(tok)),g=r.j&&r.j.data&&r.j.data.granular_scopes;if(!Array.isArray(g))return {ids:[],all:false};const L=g.filter(x=>x.scope==='pages_manage_posts'||x.scope==='pages_show_list');return {ids:[...new Set(L.flatMap(x=>x.target_ids||[]).map(String))].filter(x=>/^\\d{5,20}$/.test(x)).slice(0,20),all:L.some(x=>!x.target_ids)};}
async function socLink(env,tok){""")
r(" if(!pages.length)throw new Error('Nessuna Pagina ricevuta."," const pk=await socPick(env,tok),lost=[];for(const id of pk.ids){if(pages.some(p=>p.id===id))continue;const q=await socMeta(tok,id+'?fields=id,name,access_token,instagram_business_account%7Bid,username%7D'),x=q.j;if(x&&x.access_token)pages.push({id:String(x.id),name:String(x.name||''),tok:x.access_token,ig:x.instagram_business_account?String(x.instagram_business_account.id):'',iu:x.instagram_business_account&&x.instagram_business_account.username||''});else lost.push(id+(q.err?': '+q.err:''));}\n if(!pages.length)throw new Error((lost.length?'Meta non apre la Pagina '+lost.join(', ')+'. ':'')+'Nessuna Pagina ricevuta.")
r("await ofTokPut(env,'metapub',{pages,miss,at:Date.now()});return {pages,miss};}","await ofTokPut(env,'metapub',{pages,miss,at:Date.now()});return {pages,miss,lost,all:pk.all};}")
r("' (senza Instagram)')).join(', ')+'. Apri Annunci, Pubblica.","' (senza Instagram)')).join(', ')+'.'+(k.lost.length?' Meta non ha aperto: '+k.lost.join(', ')+'.':'')+(k.all?' Se manca una Pagina, ricollega, tocca «Modifica impostazioni» e spuntala dentro «Attiva solo le risorse (Pagine) attuali».':'')+' Apri Annunci, Pubblica.")
open(sys.argv[2],'w',newline='').write(s)
