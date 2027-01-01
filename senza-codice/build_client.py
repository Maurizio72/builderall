# Punti senza codice, parte della pagina (1/1/2027). Uso: build_client.py src dst (dopo verifica)
import sys,os
D=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(sys.argv[1],newline='',encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
r("function usT(){return USP[L()]||USP.fr;}",open(D+'link.js',encoding='utf8').read()+"function usT(){return USP[L()]||USP.fr;}")
# al tocco su «Usa i miei punti» niente email da sola: si apre la riga con i due modi
r(" if(s.k==='need'){MNEXT=function(){UP.sig='';renderCart();};MEM=ME.email;MST='code';mePost('/api/me/start',{email:ME.email,lang:L()},meSent);meOpen(true);return;}\n","")
r("h=s.k==='ok'?'<span>'","h=s.k==='need'||s.k==='join'&&!meIn()?lkRow(s.k):s.k==='ok'?'<span>'")
# dentro il carrello si chiede il bottone, mai il codice
r("mePost('/api/me/start',{email:em,lang:L()},meSent);mePaint();}","mePost('/api/me/start',{email:em,lang:L(),link:!!meHere()},meSent);mePaint();}")
r("function meSent(){try{if(meHere())localStorage.setItem('rosso_nx',JSON.stringify({t:Date.now(),m:CMODE}));","function meSent(j){LNK=meHere()?{m:j&&j.minutes||10}:null;try{if(meHere())lkKeep();")
r("MST='code';MCOD=GOFF||meIn();mePaint();meFocus();}","MST='code';MCOD=!LNK&&(GOFF||meIn());mePaint();if(LNK){var q=document.querySelector('#v3cart .v3cb');if(q){q.scrollTop=0;setTimeout(function(){q.scrollTop=0;},80);}}else meFocus();}")
r("ft='<div class=\"mft\">'+(MCOD?'':'<button type=\"button\" id=\"v3meh\">'","ft='<div class=\"mft\">'+(MCOD||LNK?'':'<button type=\"button\" id=\"v3meh\">'")
r("  else{tt=pt.ti;h='<div class=\"mcard mlt\"","  else if(LNK){tt=pt.ti;h='<p class=\"mi lk\">'+esc(lkT().s.replace('{m}',MEM))+'</p>'+er+(bx?'<a class=\"mbt\" id=\"v3mebx\" href=\"'+bx[1]+'\" target=\"_blank\" rel=\"noopener\">'+esc(pt.o.replace('{p}',bx[0]))+'</a>':'')+lkTry()+ft;}\n  else{tt=pt.ti;h='<div class=\"mcard mlt\"")
r("esc(GOFF?(MPT[L()]||MPT.fr).i:t.i)+'</p><input id=\"v3mem\"","esc(meHere()?lkT().i:GOFF?(MPT[L()]||MPT.fr).i:t.i)+'</p><input id=\"v3mem\"")
r("id=\"v3mes\"'+dis+'>'+esc(t.send)+'</button>'","id=\"v3mes\"'+dis+'>'+esc(meHere()?lkT().l:t.send)+'</button>'")
# ritorno dal bottone: il carrello si ritrova al passo di prima, per tutta la vita del bottone
r("localStorage.getItem('rosso_nx')||'null');}catch(_){}if(!g||!(Date.now()-g.t<9e5))g=null;}","localStorage.getItem('rosso_nx')||'null');}catch(_){}if(!g||!(Date.now()-g.t<18e5))g=null;}")
r("MCK=!!(inl&&p[1]&&g.s==='check')","MCK=!!(inl&&g.s==='check')")
# sessione scaduta all'invio: la riga, non un codice
css=''.join(open(D+'link.css',encoding='utf8').read().splitlines());assert '"' not in css and '\\' not in css
e=s.rindex("document.head.appendChild(s);})();");e+=len("document.head.appendChild(s);})();")
s=s[:e]+"\n(function(){var s=document.createElement('style');s.id='v3lkc';s.textContent=\""+css+"\";document.head.appendChild(s);})();"+s[e:]
open(sys.argv[2],'w',newline='',encoding='utf8').write(s)
