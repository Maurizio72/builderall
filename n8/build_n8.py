# N-08: indirizzi diretti #/qr, #/rete, #/wallet. Uso: build_n8.py client_src client_dst   (partenza: wk255, sito v116). Regola comune a tutti i siti: nessun nome di locale.
import sys
s=open(sys.argv[1],newline='').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]);s=s.replace(a,b)
RX="/^#\\/(home|menu|prenota|altro|carrello|p\\/([a-z]+))$/"
r("h.match("+RX+")","h.match(RX3)",2)
r("var CUR='home',SUBK='',LAND=false;","var CUR='home',SUBK='',LAND=false,MEK=false;\n/* Indirizzi diretti (N-08, 28/12/2026): «Il mio QR», «Rete» e il Wallet, che è Rete con i movimenti aperti. Aprono una pagina, non danno accesso: chi non è entrato trova l'ingresso. I vecchi #/p/qr, #/p/rete e #/p/movim portano qui. */\nvar RX3=/^#\\/(home|menu|prenota|altro|carrello|qr|rete|wallet|p\\/([a-z]+))$/;\nfunction dirAt(){return CUR!=='sub'?'':SUBK==='qr'?'qr':SUBK==='rete'?(WOP?'wallet':'rete'):'';}\nfunction dirUrl(){var a=dirAt();if(a&&location.hash!=='#/'+a)try{history.replaceState(Object.assign({},history.state,{v3:a}),'','#/'+a);}catch(_){}}\n")
r("function go3(r,k,noPush){if(r==='sub'&&k==='movim'){k='rete';WOP=true;}var pr=r;if(r==='sub'){pr='p/'+k;}","function go3(r,k,noPush){if(r==='sub'&&k==='movim')r='wallet';if(r==='rete'||r==='wallet'){WOP=r==='wallet';k='rete';r='sub';}else if(r==='qr'){k='qr';r='sub';}var pr=r;if(r==='sub')pr=k==='qr'?'qr':k==='rete'?(WOP?'wallet':'rete'):'p/'+k;")
r("else if(!hs||hs.v3!==pr)try{history.replaceState(Object.assign({},hs,{v3:pr}),'');}catch(_){}","else if(!hs||hs.v3!==pr)try{history.replaceState(Object.assign({},hs,{v3:pr}),'',r==='sub'?'#/'+pr:undefined);}catch(_){}")
r("qr:'#/p/qr',rete:'#/p/rete'","qr:'#/qr',rete:'#/rete'")
# il Wallet aperto o chiuso sul posto si legge anche nell'indirizzo
r("else if(a==='wal'){WOP=!WOP;MNF='all';walDraw();","else if(a==='wal'){WOP=!WOP;MNF='all';dirUrl();walDraw();")
r("MNF='up';WOP=true;walDraw();","MNF='up';WOP=true;dirUrl();walDraw();")
# aperto da fuori: sotto c'è la Home, così «Indietro» non esce dal sito
r("buildBook();all3();fromHash();fitTop();","buildBook();all3();var DS0=history.state;fromHash();if(dirAt()&&!(DS0&&DS0.v3))try{var d8=dirAt();history.replaceState({v3:'home',n:0},'','#/home');history.pushState({v3:d8,n:1},'','#/'+d8);}catch(_){}fitTop();")
# finché non si sa chi è, si aspetta: niente «Entra» a chi è già entrato
r("if(sq!==MESQ)return;ME=j&&j.ok?j:null;if(meIn()&&MST!=='form'","MEK=true;if(sq!==MESQ)return;ME=j&&j.ok?j:null;if(meIn()&&MST!=='form'")
r("meUse();meBtn();meSync();bkFill();}).catch(function(){});}","meUse();meBtn();meSync();bkFill();}).catch(function(){MEK=true;meSync();});}")
r("function meDoor(k){MNEW=false;","function meDoor(k){MEK=true;MNEW=false;")
r("if(!meIn())h=ask(t.ql);else if(QR.no)","if(!meIn())h=MEK||ME?ask(t.ql):'<div class=\"qw\"><div class=\"qq ld\"></div></div>';else if(QR.no)")
r("if(!meIn())h=mnMsg('👥',t.lg,'','@me',m.lgB);","if(!meIn()&&!MEK&&!ME)h='<div class=\"ms\"></div><div class=\"ms\"></div><div class=\"ms\"></div>';else if(!meIn())h=WOP?mnMsg('💳',m.lg,'','@me',m.lgB):mnMsg('👥',t.lg,'','@me',m.lgB);")
# dopo l'ingresso si resta sulla pagina chiesta: codice, bottone dell'email, Google
r("if(MNEXT&&MNEXT.pf){meGo();return;}mePaint();}","if(MNEXT&&MNEXT.pf){meGo();return;}if(dirAt()&&(ME.member||ME.down)){MNEXT=null;meClose();return;}mePaint();}")
r("localStorage.setItem('rosso_nx',JSON.stringify({t:Date.now(),m:CMODE}));else","localStorage.setItem('rosso_nx',JSON.stringify({t:Date.now(),m:CMODE}));else if(dirAt())localStorage.setItem('rosso_nx',JSON.stringify({t:Date.now(),r:dirAt()}));else")
r("m:meHere(),y:PAY,s:CS})","m:meHere(),y:PAY,s:CS,r:dirAt()})")
r("CS='info';renderCart();}\n /* Tornato da Google senza conferma","CS='info';renderCart();}else if(g&&['qr','rete','wallet'].indexOf(g.r)>=0)go3(g.r);\n /* Tornato da Google senza conferma")
open(sys.argv[2],'w',newline='').write(s)
