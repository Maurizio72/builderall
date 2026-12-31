#!/usr/bin/env python3
"""Banda dei punti a ordine finito (coda dell'ispettore, 31/12/2026 ore 19:18, foto di Maurizio dal sito di prova, ordine T1027).
1. A ordine finito niente futuro: «sono arrivati» solo quando YouFive l'ha detto; prima «stanno arrivando». Un tasto solo.
2. Punti, mai sconti: via «remise / sconto / off / korting» dalle frasi dei punti, nelle 4 lingue. «Remise» come consegna dell'ordine e la riga dello sconto del listino restano.
Si costruisce sopra n32. Uso: python3 banda/build.py server|pagina <src> <dst>. Niente sul sito vero senza l'«invia» di Maurizio."""
import json,sys
def one(s,a,b,n=1):
    c=s.count(a);assert c==n,(c,a[:160]);return s.replace(a,b)
def server(s):
    # al cliente va solo: arrivati (2), mandati per email (1), niente punti (-1), non ancora (0). E quanti.
    s=one(s,"/* Un passo fatto qui: prima lo si dice a YouFive","/* I punti di un ordine finito, come li ha detti YouFive. Il sito di prova non chiama YouFive: qui si vede l'esito buono, con i punti stimati. */\nconst ptEnd=(p,t)=>{const m=/^(credited|already|sent|none):(\\d+)/.exec(p||'');return m?{s:{credited:2,already:2,sent:1,none:-1}[m[1]],n:+m[2]}:{s:t&&p==='err:prova'?2:0,n:0};};\n/* Un passo fatto qui: prima lo si dice a YouFive")
    s=one(s,"SELECT status,num,slot,mode,code,ptime,total,hist,pv,pvt,phone,CASE","SELECT status,num,slot,mode,code,ptime,total,hist,pv,pvt,phone,pass,test,CASE")
    return one(s,"const nv=pvPub(r);delete r.pv;delete r.pvt;delete r.phone;","const nv=pvPub(r);if(r.status==='done')r.pe=ptEnd(r.pass,r.test);delete r.pass;delete r.test;delete r.pv;delete r.pvt;delete r.phone;")
BT={'fr':{'u':'à utiliser sur une prochaine commande','ok':'Vos {p} points sont arrivés','at':'Vos {p} points vous attendent','ats':'Ouvrez l’e-mail que nous vous avons envoyé.','w':'Vos {p} points arrivent','ws':'Encore quelques instants.','go':'Voir mes points'},
'it':{'u':'da usare su un prossimo ordine','ok':'I tuoi {p} punti sono arrivati','at':'I tuoi {p} punti ti aspettano','ats':'Apri l’email che ti abbiamo mandato.','w':'I tuoi {p} punti stanno arrivando','ws':'Ancora qualche istante.','go':'Vedi i miei punti'},
'en':{'u':'to use on a future order','ok':'Your {p} points have arrived','at':'Your {p} points are waiting for you','ats':'Open the email we sent you.','w':'Your {p} points are on their way','ws':'Just a few moments.','go':'See my points'},
'nl':{'u':'te gebruiken bij een volgende bestelling','ok':'Je {p} punten zijn binnen','at':'Je {p} punten wachten op je','ats':'Open de e-mail die we je stuurden.','w':'Je {p} punten zijn onderweg','ws':'Nog even geduld.','go':'Bekijk mijn punten'}}
W=[('{e} de remise"','{e} en points"'),('{e} de remise en points vous attendent','{e} en points vous attendent'),('{e} di sconto"','{e} in punti"'),('{e} di sconto in punti per','{e} in punti per'),('rwB:"{e} off"','rwB:"{e} in points"'),('{e} off in points will','{e} in points will'),('{e} korting"','{e} in punten"'),('{e} korting in punten op','{e} in punten op')]
M=[("i:'Entre ton e-mail : on t’envoie un code pour voir ta remise.'","i:'Entre ton e-mail : on t’envoie un code pour voir tes points.'"),("'Ta remise disponible'","'Tes points disponibles'"),('Tu as déjà {e} de remise sur ton compte','Tu as déjà {e} en points sur ton compte'),
('ti mandiamo un codice per vedere il tuo sconto.','ti mandiamo un codice per vedere i tuoi punti.'),("'Il tuo sconto disponibile'","'I tuoi punti disponibili'"),('Hai già {e} di sconto nel tuo conto','Hai già {e} in punti nel tuo conto'),
('we send you a code to see your discount.','we send you a code to see your points.'),("'Your available discount'","'Your available points'"),('You already have {e} off in your account','You already have {e} in points in your account'),
('we sturen je een code om je korting te zien.','we sturen je een code om je punten te zien.'),("'Je beschikbare korting'","'Je beschikbare punten'"),('Je hebt al {e} korting op je account','Je hebt al {e} in punten op je account'),
('"Votre remise disponible"','"Vos points disponibles"'),('Vous avez déjà {e} de remise sur votre compte','Vous avez déjà {e} en points sur votre compte'),('"Uw beschikbare korting"','"Uw beschikbare punten"')]
CSS=".v3pe{display:flex;align-items:center;gap:10px;margin:0;padding:8px 12px;border-radius:16px;border:1.5px solid #2ee59d;background:rgba(46,229,157,.09);text-align:left}.v3pe>span{flex:1;min-width:0;display:block}.v3pe b{display:block;font:800 .98rem/1.2 Inter,sans-serif;color:#d9fff0}.v3pe small{display:block;margin-top:2px;font:600 .78rem/1.25 Inter,sans-serif;color:#b9c2cc}.v3pe .v3b{flex:none;width:auto;min-height:44px;padding:0 14px;white-space:nowrap}"
def pagina(c):
    for a,b in W+M:c=one(c,a,b)
    c=one(c,"function grOneH(){","/* A ordine finito (31/12/2026): cosa è successo davvero ai punti, e un tasto solo per vederli. Se sotto l'ordine c'è già un altro passo, il tasto è quello. */\nvar PET="+json.dumps(BT,ensure_ascii=False)+";function peT(){return PET[L()]||PET.fr;}\nfunction peH(b){var t=peT(),e=LAST.pe||{s:0,n:0},n=e.n||LAST.pn||Math.round(LAST.pts*100),v=eur(e.n&&LAST.pn?LAST.pts*e.n/LAST.pn:LAST.pts)+' €',k=e.s===2?'ok':e.s===1?'at':'w';if(e.s<0)return '';return '<div class=\"v3pe\" role=\"status\"><span><b>'+(e.s?'⭐ ':'⏳ ')+esc(t[k].replace('{p}',rtN(n)))+'</b><small>'+esc(k==='ok'?'= '+v+' '+t.u:t[k==='at'?'ats':'ws'])+'</small></span>'+(e.s&&!b?'<button type=\"button\" class=\"v3b red\" data-pe=\"1\">'+esc(t.go)+'</button>':'')+'</div>';}\ndocument.addEventListener('click',function(e){if(!e.target.closest||!e.target.closest('[data-pe]'))return;vib(10);go3('wallet');if(!meIn()){MNEXT=null;MNEW=false;MST='mail';meOpen();}},true);\nfunction grOneH(){")
    c=one(c,"+(grOne()&&s!=='refused'&&s!=='cancelled'?grOneH():LAST.pts","+(s==='done'&&LAST.pts&&!TAV?peH(grBand(s)||apHtml(LAST,s)):grOne()&&s!=='refused'&&s!=='cancelled'?grOneH():LAST.pts")
    c=one(c,"' = '+esc(d.rwB.replace('{e}',eur(LAST.pts)+' €'))+'</b>'","' = '+esc(eur(LAST.pts)+' €'+(grBand(s)||apHtml(LAST,s)?'':' '+peT().u))+'</b>'")
    # l'ordine è finito ma i punti arrivano un attimo dopo: si chiede ancora per tre minuti
    c=one(c,"var nv0=JSON.stringify(o.nv||null);o.nv=j.nv||null;var rvC=rv0!==JSON.stringify(o.rv)||nv0!==JSON.stringify(o.nv)","var nv0=JSON.stringify([o.nv||null,o.pe||null]);o.nv=j.nv||null;o.pe=j.pe||null;var rvC=rv0!==JSON.stringify(o.rv)||nv0!==JSON.stringify([o.nv,o.pe])")
    c=one(c,"if(sgEnd(now)){clearInterval(STT);setTimeout(renderTabs,0);}","if(sgEnd(now)){if(now!=='done'||!o.pts||!j.pe||j.pe.s||(o.pw=(o.pw||0)+1)>22)clearInterval(STT);if(was!==now)setTimeout(renderTabs,0);}")
    return one(c,".v3ck[hidden]{display:none!important}",CSS+".v3ck[hidden]{display:none!important}")
if __name__=='__main__':
    k,a,b=sys.argv[1:4];s=open(a,encoding='utf-8').read();open(b,'w',encoding='utf-8').write(server(s) if k=='server' else pagina(s))
