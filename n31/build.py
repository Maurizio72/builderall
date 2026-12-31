#!/usr/bin/env python3
"""N-31, tre richieste di Maurizio del 31/12/2026 (coda, ore 17:09, 17:14 e 17:16). Si applica sopra un server già composto: python3 n31/build.py <src> <dst>
1. Ordini › Riepilogo: ogni comanda dice 💶 o 💳; «incassato» solo se qualcuno l'ha dichiarato, se no «scelto dal cliente». Si guardano anche i sei giorni prima.
2. La banda della chiusura si vede solo in Cassa; altrove resta un puntino rosso sulla strada che porta lì.
3. Post: il sito su una riga sua, in maiuscolo, il telefono per ultimo; su Instagram «lien en bio». Facebook rifiuta i testi con un dominio (29/12): l'indirizzo intero resta sull'immagine.
Niente sul sito vero senza l'«invia» di Maurizio."""
import json,sys
def one(s,a,b,n=1):
    c=s.count(a);assert c==n,(c,a[:160]);return s.replace(a,b)
T={'it':{'o':'Oggi','r':'Riepilogo di oggi','rd':'Riepilogo · {d}','t':'Ordinato','ch':'{n} solo scelti dal cliente','l':'Come è stata pagata ogni comanda','p':'incassato','c':'scelto dal cliente','z':'Nessuna comanda in questo giorno.','h':'«Scelto dal cliente»: lo ha detto ordinando, nessuno ha confermato com’è stata pagata.','cash':'contanti','card':'carta'},
'fr':{'o':'Aujourd’hui','r':'Résumé du jour','rd':'Résumé · {d}','t':'Commandé','ch':'{n} seulement choisis par le client','l':'Comment chaque commande a été payée','p':'encaissé','c':'choisi par le client','z':'Aucune commande ce jour-là.','h':'« Choisi par le client » : il l’a dit en commandant, personne n’a confirmé le paiement.','cash':'espèces','card':'carte'}}
OFF=r"""
/* Come è stata pagata ogni comanda: «incassato» solo se qualcuno l'ha dichiarato (o il conto è stato chiuso al tavolo), se no è ciò che il cliente ha scelto ordinando. */
const pySure=o=>o.cks==='collected'||o.mode==='table'&&o.status==='done',pyBy=o=>(o.cks==='collected'&&o.ckm||o.pay)==='card'?'card':'cash';
const pyDays=()=>{const a=Date.parse(OS.day+'T12:00:00Z');return [0,1,2,3,4,5,6].map(n=>new Date(a-n*864e5).toISOString().slice(0,10));},pyD=d=>d.slice(8)+'/'+d.slice(5,7);
function pyChips(){return OS.day?'<div class="py-d" role="group">'+pyDays().map((d,i)=>'<button type="button" data-sd="'+d+'" aria-pressed="'+((OS.sd||OS.day)===d)+'">'+(i?pyD(d):PYX.o)+'</button>').join('')+'</div>':'';}
const pyN=L=>{const n=L.filter(o=>!pySure(o)).length;return n?'<small class="py-n">'+PYX.ch.replace('{n}',n)+'</small>':'';};
function pyList(ok,now){return '<div class="py"><b>'+PYX.l+'</b>'+(ok.length?ok.slice().sort((a,b)=>b.ts-a.ts).map(o=>{if(OS.openId===o.id)return tkRow(o,now);const k=pyBy(o),s=pySure(o);
 return '<button type="button" class="py-r" data-py="'+esc(o.id)+'"><i>'+(k==='card'?'💳':'💶')+'</i><span><b>'+PYX[k]+'</b><small>#'+esc(o.code||o.num)+' · '+ordHm(o.ts)+' · <u class="'+(s?'y':'')+'">'+(s?'✓ '+PYX.p:PYX.c)+'</u></small></span><strong>'+eur(o.total)+'</strong></button>';}).join('')+(ok.some(o=>!pySure(o))?'<small>'+PYX.h+'</small>':''):'<small>'+PYX.z+'</small>')+'</div>';}
const pyTop=(ok,cash,card,sum,now)=>'<div class="kp" style="margin-top:8px">'+kp(eur(sum(cash)),'💶 '+PYX.cash+' ('+cash.length+')',pyN(cash))+kp(eur(sum(card)),'💳 '+PYX.card+' ('+card.length+')',pyN(card))+'</div>'+pyList(ok,now);
function pyBind(el){el.querySelectorAll('[data-py]').forEach(b=>b.onclick=()=>{OS.openId=b.dataset.py;ordPaint();});el.querySelectorAll('[data-sd]').forEach(b=>b.onclick=async()=>{const d=b.dataset.sd;OS.sd=d===OS.day?'':d;OS.openId=null;dvib(8);ordPaint();if(OS.sd)await ordPoll();});}
/* La banda della chiusura vive in Cassa; altrove un puntino sul tasto che porta lì. */
function kxNwV(){const b=$('kxNw');if(b)b.hidden=TAB!=='cassa';const n=!!(b&&b.innerHTML);if(DKS.cz!==n){DKS.cz=n;try{dockR();}catch(e){}}document.querySelectorAll('#subnav .sb').forEach(x=>{const p=PG&&dPages(dGroup(PG)||[0,0,0,0,[]],dTabs())[+x.dataset.j];x.classList.toggle('cz',n&&!!p&&p.t==='cassa');});}
"""
CSS=".py{display:grid;gap:6px;margin-top:12px}.py-d{display:flex;gap:6px;overflow-x:auto;margin:10px 0 2px;scrollbar-width:none}.py-d button{flex:0 0 auto;min-height:44px;padding:0 13px;border-radius:13px;border:1.5px solid #2a3240;background:#0d1118;color:#fff;font:700 .9rem Inter,system-ui,sans-serif}.py-d button[aria-pressed=true]{border-color:#22d3ee;background:#0b2830}.py-r{display:flex;align-items:center;gap:11px;width:100%;min-height:54px;padding:7px 12px;border-radius:14px;border:1px solid #2a3240;background:#0d1118;color:#fff;text-align:left;font:inherit}.py-r i{font-style:normal;font-size:1.45rem}.py-r span{flex:1;min-width:0}.py-r span b,.py-r span small{display:block}.py-r span b::first-letter{text-transform:uppercase}.py-r small{color:#c6cbd4;overflow-wrap:anywhere}.py-r u{text-decoration:none;color:#ffb4b9;font-weight:700}.py-r u.y{color:#2ee59d}.py-r strong{font-size:1.12rem;white-space:nowrap}.py-n{display:block;color:#ffb4b9}#kxNw[hidden]{display:none}#app:has(#p_cassa:not([hidden])) #kxNw .fm-c{display:flex}#app:has(#p_cassa:not([hidden]) .kx-s) #kxNw .fm-c{display:none}#kxNw .fm-c span{min-width:0;flex:1;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}#kxNw .fm-c button{flex:0 0 auto}.dk-b .dk-i{position:relative}.dk-cz{position:absolute;top:-3px;left:-5px;width:10px;height:10px;border-radius:50%;background:#ff3b44;box-shadow:0 0 0 2px #0f1015}.sb.cz::after{content:'';display:inline-block;width:8px;height:8px;margin-left:6px;border-radius:50%;background:#ff3b44;vertical-align:middle}"
def office(v,l):
    x=T[l];v=one(v,"function ordSum(now){const T=(OS.rows||[]).filter(o=>o.day===OS.day),","const PYX="+json.dumps(x,ensure_ascii=False)+";"+OFF+"function ordSum(now){const T=(OS.rows||[]).filter(o=>o.day===(OS.sd||OS.day)),")
    v=one(v,"const by=o=>o.ckm||o.pay,cash=ok.filter(o=>by(o)!=='card'),card=ok.filter(o=>by(o)==='card')","const cash=ok.filter(o=>pyBy(o)!=='card'),card=ok.filter(o=>pyBy(o)==='card')")
    title="'+(OS.sd?PYX.rd.replace('{d}',pyD(OS.sd)):PYX.r)+'"
    if l=='it':v=one(v,'<b>Riepilogo di oggi</b><div class="kp" style="margin-top:8px">','<b>'+title+"</b>'+pyChips()+pyTop(ok,cash,card,sum,now)+'<div class=\"kp\" style=\"margin-top:12px\">");v=one(v,"'Ordinato oggi'","PYX.t")
    else:v=one(v,'"<div class=\\"card os-sum\\"><b>Résumé du jour</b><div class=\\"kp\\" style=\\"margin-top:8px\\">"',"'<div class=\"card os-sum\"><b>"+title+"</b>'+pyChips()+pyTop(ok,cash,card,sum,now)+'<div class=\"kp\" style=\"margin-top:12px\">'");v=one(v,"'Commandé aujourd’hui'","PYX.t")
    q="'" if l=='it' else '"'
    for k,e in (('cash','💶 '+x['cash']),('card','💳 '+x['card'])):v=one(v,"kp(eur(sum("+k+")),"+q+e+" ("+q+"+"+k+".length+')')+",'')
    v=one(v,"+kp(ko,","+kp(OS.sd?'—':ko,")
    v=one(v,"api0('siteorders',OS.past?{past:true}:{})","api0('siteorders',OS.past||OS.sd?{past:true}:{})")
    v=one(v,"function ordBind(el){","function ordBind(el){pyBind(el);")
    # la comanda dice il modo dichiarato, se c'è
    v=one(v,"""<i class="'+(o.pay==='card'?'cd':'ca')+'">'+(o.pay==='card'?""","""<i class="'+(pyBy(o)==='card'?'cd':'ca')+'">'+(pyBy(o)==='card'?""")
    # banda della chiusura
    v=one(v,"$('app').prepend(b);}\n const x=L[0],bad=","$('app').prepend(b);}setTimeout(kxNwV,0);\n const x=L[0],bad=")
    v=one(v,"<span>✉️ <b>'+x.code+'</b> · '+kxN(x)+(bad?' · ⚠️ '+KT.nb:' · ✓ '+KT.ng)+","<span>'+(bad?'⚠️ '+KT.nb:'✓ '+KT.ng)+' · <b>'+x.code+'</b> · '+kxN(x)+")
    v=one(v,"b.innerHTML='';kxTo(bo.id);","b.innerHTML='';kxNwV();kxTo(bo.id);")
    v=one(v,"nav.hidden=!h;document.body.classList.toggle('sub-on',!!h);","nav.hidden=!h;setTimeout(kxNwV,0);document.body.classList.toggle('sub-on',!!h);")
    v=one(v,"+(n?'<i>'+n+'</i>':'')+'</span>'+(g[0]==='set'","+(n?'<i>'+n+'</i>':'')+(g[0]==='ord'&&DKS.cz?'<u class=\"dk-cz\"></u>':'')+'</span>'+(g[0]==='set'")
    # testo pronto della pizza del giorno
    v=one(v,"'👉 Commandez en ligne : l’adresse est sur la photo · ☎️ 067 84 40 07','🍰 Et sur notre site, 2 tiramisù offerts chaque jour aux gagnants de nos jeux.','','📍 Rue du Messager d’Anvers 5, Nivelles · À emporter · Livraison · 12 places','#Nivelles #PizzaNapolitaine #ROSSO #'+tag]","'👉 COMMANDEZ SUR NOTRE SITE : l’adresse est en grand sur la photo','🍰 Chaque jour, 2 tiramisù offerts aux gagnants de nos jeux.','','📍 Rue du Messager d’Anvers 5, Nivelles · À emporter · Livraison · 12 places','#Nivelles #PizzaNapolitaine #ROSSO #'+tag,'','☎ 067 84 40 07']")
    return v
def srv(s):
    assert 'PYX' not in s,'già dentro'
    for name,l in (('const OFFICE_JS=','it'),('const OFFICE_JS_FR=','fr')):
        i=s.index(name+'"')+len(name);v,n=json.JSONDecoder(strict=False).raw_decode(s[i:]);s=s[:i]+json.dumps(office(v,l),ensure_ascii=False)+s[i+n:]
    i=s.index('const OFFICE_CSS="')+len('const OFFICE_CSS=');v,n=json.JSONDecoder(strict=False).raw_decode(s[i:]);s=s[:i]+json.dumps(v+CSS,ensure_ascii=False)+s[i+n:]
    # post del tiramisù: il sito subito dopo il testo, il telefono ultima riga
    old=r"\n\n👉 {appel} notre site · ☎️ 067 84 40 07\n📍 Rue du Messager d’Anvers 5, Nivelles\n#Nivelles #Tiramisu #ROSSO'";new=r"\n\n👉 {appel} notre site\n\n📍 Rue du Messager d’Anvers 5, Nivelles\n#Nivelles #Tiramisu #ROSSO\n\n☎ 067 84 40 07'"
    s=one(s,old,new,2)
    s=one(s,"for(const k of ['win','no'])t[k]=String(t[k]).replace(/ rossopizzeria\\.be(?:\\/\\w+)?(?![\\w.])/g,' notre site · ☎️ 067 84 40 07');","for(const k of ['win','no'])t[k]=socOrd(String(t[k]).replace(/ rossopizzeria\\.be(?:\\/\\w+)?(?![\\w.])/g,' notre site · ☎️ 067 84 40 07'));")
    s=one(s,"async function socCfg(env,tt){","""/* Testi salvati prima del 31/12: il telefono esce dalla riga del sito e va in fondo. Su Instagram il testo non si tocca: si manda al link in bio. */
const SOC_TEL='☎ 067 84 40 07',socOrd=x=>/👉[^\\n]*notre site ?· ?☎️? ?067 84 40 07/i.test(x)?x.replace(/(👉[^\\n]*notre site) ?· ?☎️? ?067 84 40 07/i,'$1').trimEnd()+'\\n\\n'+SOC_TEL:x;
const socFor=(net,x)=>net==='ig'?String(x||'').replace(/👉[^\\n]*notre site[^\\n]*/i,'👉 LIEN EN BIO · ROSSO Pizzeria'):x;
async function socCfg(env,tt){""")
    s=one(s,".split('{appel}').join(await socCall(env,tt,day)).slice(0,2200);",".split('{appel} notre site').join((await socCall(env,tt,day)+' notre site').toLocaleUpperCase('fr')).split('{appel}').join(await socCall(env,tt,day)).slice(0,2200);")
    s=one(s,"caption:p.text","caption:socFor('ig',p.text)",2)
    s=one(s,"(x.caption||'').trim()===p.text.trim()","(x.caption||'').trim()===socFor('ig',p.text).trim()")
    return s
if __name__=='__main__':
    a,b=sys.argv[1:3];x=open(a,newline='',encoding='utf8').read();open(b,'w',newline='',encoding='utf8').write(srv(x))
