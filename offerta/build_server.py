# Offerta del momento: niente promessa a chi l'ha già avuta (2/1/2027, video di Maurizio, ordine T1051). Uso: build_server.py src dst, sopra presi/
import sys
s=open(sys.argv[1],newline='',encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
r("if(u.pathname==='/api/order/plus')return pdCart(env,u,ctx);","if(u.pathname==='/api/order/plus')return pdCart(env,u,ctx,req);")
r("async function pdCart(env,u,ctx){const test=u.hostname.endsWith('workers.dev');if(!await pdOn(env,test))return SOJ({ok:true,on:false});","""/* Chi è entrato con la sua email e oggi ha già preso l'offerta non la rivede, da nessun telefono: prima la ruota la riproponeva e l'ordine veniva rifiutato all'invio. Si guarda solo la sua sessione, mai un telefono scritto a mano. */
async function pdMio(env,req,test){try{const r=req&&await meSess(env,req);if(!r)return false;await pdTab(env);return !!await env.DB.prepare('SELECT 1 x FROM site_plus p JOIN site_orders o ON o.id=p.oid WHERE p.test=?1 AND p.day=?2 AND lower(o.email)=?4 AND '+PD_ALIVE+' LIMIT 1').bind(test?1:0,pzDay(Date.now()),0,String(r.email).toLowerCase()).first();}catch(e){return false;}}
async function pdCart(env,u,ctx,req){const test=u.hostname.endsWith('workers.dev');if(!await pdOn(env,test))return SOJ({ok:true,on:false});if(await pdMio(env,req,test))return SOJ({ok:true,on:true,left:0,t:(await soPrize(env,test)).left>0,l:[]});""")
if "if(p==='site-pass'){" in s:
    r("|site-friend|site-reservation)$/.exec(p)","|site-friend|site-reservation|site-offer)$/.exec(p)")
    r("if(p==='site-pass'){","""/* Offerta del momento FINTA: da quando il menu di YouFive porta le offerte, il posto si chiede a YouFive; senza questa risposta il sito di prova rifiutava sempre. Una per cellulare al giorno; un ordine rifiutato la libera. */
 if(p==='site-offer'){if(b.action==='release')return J({released:true});if(b.action!=='hold')return J({error:'INVALID_REQUEST'},400);const ph=x=>String(x||'').replace(/\\D/g,'').slice(-9),l=(await PR_DB.prepare("SELECT o.phone FROM site_plus p JOIN site_orders o ON o.id=p.oid WHERE p.test=1 AND p.day=?1 AND p.oid<>?2 AND o.status NOT IN ('refused','cancelled')").bind(pzDay(Date.now()),String(b.orderRef).slice(2)).all()).results||[];return l.some(x=>ph(x.phone)===ph(b.phone))?J({error:'OFFER_UNAVAILABLE'},409):J({held:b.points});}
 if(p==='site-pass'){""")
open(sys.argv[2],'w',newline='',encoding='utf8').write(s)
