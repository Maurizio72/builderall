/* ===== «Segui il tuo ordine» (N-05, 28/12/2026): i passi li decide il locale dall'Office o dall'app YouFive, qui si mostrano. L'ordine in corso resta sul telefono finché non è chiuso: da menu e carrello si ritrova con un tocco. ===== */
var SGT={fr:{s:['Envoyée','Acceptée','En cuisine','En route','Livrée'],p:['Prête','Retirée'],w:'En attente du restaurant',k:'Laissez cette page ouverte : elle avance toute seule.',off:'Pas de connexion : je réessaie tout seul.',my:'MA COMMANDE',od:'Commande {c}',clr:'Vider le panier',clr2:'Tout vider ?',ai:'Installer l’app',pr:'Nouvelle heure proposée'},
it:{s:['Inviato','Accettato','In cucina','In viaggio','Consegnato'],p:['Pronto','Ritirato'],w:'In attesa del ristorante',k:'Lascia aperta questa pagina: avanza da sola.',off:'Connessione assente: riprovo da solo.',my:'IL MIO ORDINE',od:'Ordine {c}',clr:'Svuota il carrello',clr2:'Svuotare tutto?',ai:'Installa l’app',pr:'Nuovo orario proposto'},
en:{s:['Sent','Accepted','Cooking','On its way','Delivered'],p:['Ready','Collected'],w:'Waiting for the restaurant',k:'Keep this page open: it updates by itself.',off:'No connection: I’ll keep trying.',my:'MY ORDER',od:'Order {c}',clr:'Empty the basket',clr2:'Empty everything?',ai:'Install the app',pr:'New time offered'},
nl:{s:['Verstuurd','Aanvaard','In de keuken','Onderweg','Geleverd'],p:['Klaar','Afgehaald'],w:'Wacht op het restaurant',k:'Laat deze pagina open: ze gaat vanzelf verder.',off:'Geen verbinding: we proberen opnieuw.',my:'MIJN BESTELLING',od:'Bestelling {c}',clr:'Mandje leegmaken',clr2:'Alles wissen?',ai:'App installeren',pr:'Nieuw tijdstip voorgesteld'}};
var SGF=0;
function sgT(){return SGT[L()]||SGT.fr;}
function sgS(o){var s=o&&o.st||'pending';return ({'new':'pending','accepted':'confirmed'})[s]||s;}
function sgEnd(s){return s==='done'||s==='cancelled'||s==='refused';}
/* In corso: non chiuso, e non più vecchio di 14 ore (4 giorni per chi ha scelto un giorno più avanti). */
function sgLive(o){return !!(o&&o.id&&o.k&&!sgEnd(sgS(o))&&Date.now()-o.ts<(/^\d\d\/\d\d /.test(o.slot||'')?3456e5:504e5));}
function sgOn(){return !TAV&&!TM&&sgLive(LAST);}
function sgAt(s){return {pending:1,proposed:1,confirmed:1,preparing:2,ready:LAST.mode==='delivery'?2:3,delivering:3,done:5}[s]||0;}
function sgNames(){var t=sgT();return LAST.mode==='delivery'?t.s:t.s.slice(0,3).concat(t.p);}
function sgLine(){var s=sgS(LAST);return s==='pending'?sgT().w:s==='proposed'?sgT().pr:sgNames()[Math.min(4,sgAt(s))];}
function sgBar(){return sgOn()?'<button type="button" class="v3sgb"><i>'+(PHI[sgS(LAST)]||'⏳')+'</i><b>'+esc(sgT().od.replace('{c}',LAST.code))+'</b><span>'+esc(sgLine())+' ›</span></button>':'';}
function sgHour(k){var h=LAST.h||[],i;if(k===0)return LAST.ts;var w=[0,['confirmed'],['preparing'],LAST.mode==='delivery'?['delivering']:['ready'],['done']][k];for(i=h.length-1;i>=0;i--)if(w.indexOf(h[i][0])>=0)return h[i][1];return 0;}
/* Cinque passi su una riga: fatti in verde con l'ora vera, quello di adesso acceso. */
function sgList(s){var at=sgAt(s),ic=['📨','✓','👨‍🍳',LAST.mode==='delivery'?'🛵':'🛍',LAST.mode==='delivery'?'🏠':'🍕'],wait=s==='pending'||s==='proposed';
 return '<ol class="v3tl" data-at="'+at+'">'+sgNames().map(function(x,i){var c=i<at||(i===1&&s==='confirmed')?'ok':i===at?'on':'';if(s==='confirmed'&&i===2)c='nx';var h=c==='ok'||c==='on'&&!wait?sgHour(i):0;return '<li class="'+c+(wait&&i===1?' wt':'')+'"'+(c==='on'?' aria-current="step"':'')+'><i>'+(c==='ok'?'✓':wait&&i===1?'⏳':ic[i])+'</i><b>'+esc(x)+'</b><small>'+(h?esc(new Date(h).toLocaleTimeString('fr-BE',{timeZone:'Europe/Brussels',hour:'2-digit',minute:'2-digit'})):'')+'</small></li>';}).join('')+'</ol>';}
function sgKeep(){var t=sgT(),ins=!instApp()&&!!window.__bip&&SGF<2;return '<div class="v3kp'+(SGF>1?' off':'')+'" role="status"><span>'+esc(SGF>1?t.off:t.k)+'</span>'+(ins?'<button type="button" id="v3sgi">'+esc(t.ai)+'</button>':'')+'</div>';}
function sgShow(){actUpd();if(CUR==='carrello'&&(CS==='done'||CS==='cart'))renderCart();}
