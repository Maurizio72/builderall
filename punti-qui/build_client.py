# «Utiliser mes points» accanto al totale e verifica in una videata (1/1/2027). Uso: build_client.py src dst
import sys,json,os
D=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(sys.argv[1],newline='',encoding='utf8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:110]);s=s.replace(a,b)
def cut(a,b,n):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);i=s.index(a);j=s.index(b,i);s=s[:i]+n+s[j:]
T={'fr':dict(b='Utiliser mes points',x='Garder mes points',h='Vous avez {p} points : {u} ici, −{e} €.',f='Essai : la commande part au prix plein.',low='Points utilisables dès {m} € de produits.',zero='Pas encore de points : ils arrivent après cette commande.',need='Vos points',er='Points indisponibles. Touchez pour réessayer.',mail='Utilisez l’e-mail de votre compte pour payer avec vos points.',mb='Corriger',join='Inscrivez-vous pour utiliser vos points.',jb='S’inscrire',wait='…',of='+{x} points avec l’offre'),
'it':dict(b='Usa i miei punti',x='Tieni i miei punti',h='Hai {p} punti: {u} qui, −{e} €.',f='Prova: l’ordine parte a prezzo pieno.',low='Punti utilizzabili da {m} € di prodotti.',zero='Ancora nessun punto: arrivano dopo questo ordine.',need='I tuoi punti',er='Punti non disponibili. Tocca per riprovare.',mail='Usa l’email del tuo account per pagare con i punti.',mb='Correggi',join='Iscriviti per usare i tuoi punti.',jb='Iscriviti',wait='…',of='+{x} punti con l’offerta'),
'en':dict(b='Use my points',x='Keep my points',h='You have {p} points: {u} here, −€{e}.',f='Trial: the order is sent at full price.',low='Points can be used from €{m} of products.',zero='No points yet: they arrive after this order.',need='Your points',er='Points unavailable. Tap to try again.',mail='Use your account email to pay with your points.',mb='Correct',join='Sign up to use your points.',jb='Sign up',wait='…',of='+{x} points with the offer'),
'nl':dict(b='Mijn punten gebruiken',x='Mijn punten bewaren',h='Je hebt {p} punten: {u} hier, −€ {e}.',f='Proef: de bestelling vertrekt aan de volle prijs.',low='Punten bruikbaar vanaf € {m} aan producten.',zero='Nog geen punten: ze komen na deze bestelling.',need='Je punten',er='Punten niet beschikbaar. Tik om opnieuw te proberen.',mail='Gebruik het e-mailadres van je account om met punten te betalen.',mb='Verbeteren',join='Schrijf je in om je punten te gebruiken.',jb='Inschrijven',wait='…',of='+{x} punten met het aanbod')}
js=open(D+'punti.js',encoding='utf8').read().replace('@@T@@',json.dumps(T,ensure_ascii=False))
css=open(D+'punti.css',encoding='utf8').read();assert '"' not in css and '\\' not in css
# riquadro del totale
r("""<div class="n"><small>'+esc(d.tot)+'</small><b id="v3ttn">'+eur(T.tot)+' €</b></div><div class="v3rv">'+ids.map""","""<div class="n"><div class="usl"><small>'+esc(d.tot)+'</small><button type="button" id="v3upb" class="v3usb"></button></div><div class="usr"><s id="v3tto" hidden></s><b id="v3ttn">'+eur(T.tot)+' €</b></div></div><div id="v3usl" role="status" hidden></div><div class="v3rv">'+ids.map""")
r("""+(gfIn(f)?gfRow():'')+(T.fee?'<div><span>'+esc(d.fee)+'</span><b>'+eur(T.fee)+' €</b></div>':'')+'</div><div class="v3ub" id="v3up" hidden></div></div>""","""+(gfIn(f)?gfRow():'')+(T.fee?'<div><span>'+esc(d.fee)+'</span><b>'+eur(T.fee)+' €</b></div>':'')+ofRow()+'</div></div>""")
r("tbPaint();rwLoad();upLoad();return;}}","upPaint();rwLoad();upLoad();return;}}")
# la lettura dei punti dice anche quando non riesce
r("UP={sig:sig,max:0};fetch('/api/me/points'","UP={sig:sig,max:0,b:1};upPaint();fetch('/api/me/points'")
r("if(UP.sig!==sig||!j||!j.ok)return;UP={","if(UP.sig!==sig)return;if(!j||!j.ok){UP={sig:sig,max:0,er:1};upPaint();return;}UP={")
r(".catch(function(){if(UP.sig===sig)UP.sig='';});}\n/* Il totale grande",".catch(function(){if(UP.sig===sig){UP={sig:sig,max:0,er:1};upPaint();}});}\n/* Il totale grande")
cut("/* Il totale grande e un solo bottone per i punti","function upTap()",js)
i=s.index("function upTap(){if(UP.need)");j=s.index("\n",i);s=s[:i]+s[j+1:]
r("function rwPaint(){pnPaint();var b=$3('v3rw');","function rwPaint(){rwDraw();if(CS==='check')ckFit();}\nfunction rwDraw(){pnPaint();var b=$3('v3rw');")
r("pdMount();bndPaint();if(CS==='info')","pdMount();bndPaint();if(CS==='check')ckFit();if(CS==='info')")
# ordine nuovo: niente resta acceso
r("CART={};CHG=[];SNAP=null;CHK=false;P","CART={};CHG=[];SNAP=null;USF=USO=false;CHK=false;P")
# un avviso sopra i tasti non spinge fuori il totale: la pagina si restringe e resta tutta in vista
r("e.style.display=t?'block':'none';}}","e.style.display=t?'block':'none';}if(CS==='check'){ckFit();var c=document.querySelector('#v3cart .v3cb');if(c)c.scrollTop=0;}}")
# stile: via quello del tasto vecchio
import re
n=len(s)
for x in [".v3tt:has(.v3ub:not([hidden])){min-height:152px}",".v3ub:not([hidden]){display:grid;grid-template-columns:minmax(0,1fr);justify-items:stretch;gap:5px;flex:none;width:100%}",".v3ub p{margin:0;color:#cfd5db;font-size:.78rem;line-height:1.3;text-align:center}",".v3ub button{display:flex;align-items:center;justify-content:space-between;gap:10px;width:100%;min-height:50px;padding:0 14px;border-radius:14px;border:1px solid #a78bfa;background:rgba(139,92,246,.2);box-shadow:0 0 16px rgba(139,92,246,.28);color:#fff;font:800 1rem/1.15 Inter,sans-serif;text-align:left;cursor:pointer}",".v3ub button b{font-size:1.25rem;white-space:nowrap}",".v3ub button.on{border-color:#2ee59d;background:rgba(46,229,157,.14);box-shadow:0 0 16px rgba(46,229,157,.25)}",".v3ub button.on b{padding:8px 12px;border-radius:10px;background:#2a3240;font-size:.86rem}",".v3ub .nd{display:none}",".v3tt:has(.v3ub:not([hidden])){min-height:122px}",".v3ub button{min-height:42px}"]: r(x,"")
css=''.join(l for l in css.splitlines())
k="(function(){var s=document.createElement('style');s.id='v3dnc';";assert s.count(k)==1
s=s.replace(k,"(function(){var s=document.createElement('style');s.id='v3usc';s.textContent=\""+css+"\";document.head.appendChild(s);})();\n"+k)
assert 'v3ub' not in s,s[s.index('v3ub')-80:s.index('v3ub')+80]
open(sys.argv[2],'w',newline='',encoding='utf8').write(s)
