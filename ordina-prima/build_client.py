# Regola di Maurizio, 31/12/2026 ore 17:16, parte del sito: prima «ordina qui», il telefono dopo. Uso: build_client.py src dst
import sys
s=open(sys.argv[1],newline='',encoding='utf8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:110]);s=s.replace(a,b)
# scheda del prodotto: c'era solo il numero di telefono. Il testo sulle allergie resta sopra i due tasti.
r("""algH(id)+'<a class="v3b" href="tel:'+TEL+'">067 84 40 07</a>');}};""","""algH(id)+(cItem(id)?'<button type="button" class="v3b red" data-ca="'+esc(id)+'" data-shx="1">'+esc(ORQ[L()]||ORQ.fr)+' · '+eur(cItem(id).p)+' €</button>':'')+'<a class="v3b" href="tel:'+TEL+'">☎ 067 84 40 07</a>');}};
var ORQ={fr:'Ajouter à ma commande',it:'Aggiungi al mio ordine',en:'Add to my order',nl:'Aan mijn bestelling toevoegen'};
document.addEventListener('click',function(e){if(e.target.closest&&e.target.closest('[data-shx]'))$3('v3sh').classList.remove('on');});""")
# avviso del locale in Home: porta al menu; resta il telefono solo con gli ordini in pausa
r("""(no?'<a class="hs an" href="tel:'+TEL+'"><span>📣 '+esc(no)+'</span>'+go+'</a>':'')""","""(no?(!(SO&&SO.pause)?'<button type="button" class="hs an" data-n7="menu"><span>📣 '+esc(no)+'</span>'+go+'</button>':'<a class="hs an" href="tel:'+TEL+'"><span>📣 '+esc(no)+'</span>'+go+'</a>'):'')""")
open(sys.argv[2],'w',newline='',encoding='utf8').write(s)
