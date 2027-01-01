# Solo grafica per il sito vero (parola di Maurizio, 1/1/2027 16:34). Parte dalla pagina pubblicata wk342p (7211a5d46335). Uso: build_client.py src dst
# Dentro: «Commande envoyée» in una videata con la barra di tasti; la riga «Commande … en attente» che si leggeva doppia. Fuori: ruota, offerta, «Utiliser mes points», condivisione sempre visibile, campo telefono, «Encore un instant…», ordina-prima.
import sys,os,re
D=os.path.dirname(os.path.abspath(__file__))+'/../'
s=open(sys.argv[1],newline='',encoding='utf8').read();S0=s
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:110]);s=s.replace(a,b)
js=open(D+'inviato/inviato.js',encoding='utf8').read()
k="bar.className='dnb';";assert js.count(k)==1;js=js.replace(k,"bar.className='dnb'+(ks.length>4?' n5':'');")
r("function renderDone(){doneDraw();bndPaint();grLoad(LAST);}","function renderDone(){doneDraw();bndPaint();grLoad(LAST);dnFit();}\n"+js)
r("bndPaint();if(CS==='info'){fitF();","bndPaint();if(CS==='done')dnFit();if(CS==='info'){fitF();")
r("Facebook et Instagram ?'","Facebook et Instagram\u00a0?'")
am=open(D+'amico/amico.css',encoding='utf8').read().splitlines()
css=''.join(open(D+'inviato/inviato.css',encoding='utf8').read().splitlines()+[l for l in am if l.startswith(('.dnb.n5','.v3sgb','#v3cart .v3cb.v3ok.dnt>.v3tt'))])
css+='@media(max-width:400px){.v3sgb{font-size:.82rem!important;gap:7px!important;padding:0 10px!important}}'
assert '"' not in css and '\\' not in css and '.sh' not in css
e=s.rindex("document.head.appendChild(s);})();");e+=len("document.head.appendChild(s);})();")
s=s[:e]+"\n(function(){var s=document.createElement('style');s.id='v3dnf';s.textContent=\""+css+"\";document.head.appendChild(s);})();"+s[e:]
for no in ("/api/order/plus","v3pdh","v3upb","rosso_pd","shBand","fetch(","localStorage"):assert s.count(no)==S0.count(no),no
open(sys.argv[2],'w',newline='',encoding='utf8').write(s)
