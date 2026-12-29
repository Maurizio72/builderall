# «Diventa sponsor» senza passi in più (Maurizio, 29/12/2026 18:52): il link nasce da solo dopo il primo ordine completato. Uso: build_n30.py client|worker|prova src dst (da wk288 / wk294 / wk294t)
import sys,re
k,src,dst=sys.argv[1:4];s=open(src,newline='').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
if k=='client':
    i=s.index('var SPT={');j=s.index('function spT(){')
    s=s[:i]+"""var SPT={fr:{t:'Devenir parrain',s:'Votre lien et votre QR d’invitation apparaissent ici automatiquement après votre première commande terminée.',e:'E-mail confirmé',p:'Nom et téléphone',c:'Première commande terminée',b:'Compléter mon profil',m:'Voir le menu',g:'Voir les étapes'},it:{t:'Diventa sponsor',s:'Il tuo link e il tuo QR d’invito compaiono qui da soli dopo il tuo primo ordine completato.',e:'Email confermata',p:'Nome e telefono',c:'Primo ordine completato',b:'Completa il profilo',m:'Vai al menu',g:'Vedi i passi'},en:{t:'Become a sponsor',s:'Your invite link and QR appear here automatically after your first completed order.',e:'Email confirmed',p:'Name and phone',c:'First order completed',b:'Complete my profile',m:'See the menu',g:'See the steps'},nl:{t:'Word sponsor',s:'Je uitnodigingslink en QR verschijnen hier vanzelf na je eerste voltooide bestelling.',e:'E-mail bevestigd',p:'Naam en telefoon',c:'Eerste bestelling voltooid',b:'Profiel aanvullen',m:'Naar het menu',g:'Bekijk de stappen'}};
"""+s[j:]
    r("/* Senza l'elenco (server di prima) vale il solo profilo. Senza nome e numero, anche il numero è da confermare. */","/* Senza l'elenco (server di prima) si sa solo che manca il profilo. */")
    r(":v.needsProfile?['profile']:[];if(m.indexOf('profile')>=0&&m.indexOf('phone')<0)m.push('phone');return m;}",":v.needsProfile?['profile','purchase']:[];return m;}")
    r("['phone',t.c]]","['purchase',t.c]]")
    r(":nx==='phone'&&!v.po?'<small>'+esc(t.n)+'</small>':'')",":nx==='purchase'?'<button type=\"button\" class=\"v3b red\" data-sp=\"menu\">'+esc(t.m)+'</button>':'')")
    r("vib(10);if(b.getAttribute('data-sp')==='qr')spGo();else{","vib(10);var k=b.getAttribute('data-sp');if(k==='qr')spGo();else if(k==='menu')go3('menu');else{")
else:
    r("x=>['email','profile','phone'].includes(x)","x=>['email','profile','purchase'].includes(x)")
    r("missing:stMis(j),po:j.phoneOpen===true,","missing:stMis(j),")
    if k=='prova':
        r("{invite:null,missing:['phone']}),phoneOpen:false,","{invite:null,missing:['purchase']}),")
        # come il server vero: ordine completato con i punti = il link nasce
        r("const m=(em&&(await kvG('sim_m_'+em))==='1')||(await kvG('sim_m_'+ph))==='1',n=Math.floor(b.grossMinor*.03);","const m=(em&&(await kvG('sim_m_'+em))==='1')||(await kvG('sim_m_'+ph))==='1',n=Math.floor(b.grossMinor*.03);if(m&&em===SIM_E)await kvS('sim_sp','1');")
        r("Comincia: non ancora sponsor","Comincia: non ha ancora ordinato");r("Comincia: già sponsor, con il suo link","Comincia: primo ordine già completato, con il suo link")
open(dst,'w',newline='').write(s)
