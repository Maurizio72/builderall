# La condivisione a fine ordine si vede sempre, sul sito di prova (1/1/2027). Uso: build_client.py src dst (dopo i26a)
import sys,os
D=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(sys.argv[1],newline='',encoding='utf8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:110]);s=s.replace(a,b)
r("function grBand(s){var g=LAST.g,t=grT();if(!g||","function grBand(s){var g=LAST.g,t=grT();if(shOn(s)&&!(meIn()&&g&&(g.s===3&&faOn()&&g.u&&!g.np||g.s===4&&grHome())))return shBand();if(!g||")
r("function grHome(){",open(D+'amico.js',encoding='utf8').read()+"function grHome(){")
r("ks=['w','l','a','i','p','k','d']","ks=['w','a','l','i','p','k','d']")
# con il regalo aperto, il tasto dell'amico pulsa finché non lo si è aperto
r("""data-dn="'+k+'" aria-selected=""","""data-dn="'+k+'"'+(k==='a'&&DNO.k!=='a'&&DNA!==o.id?' class="pl"':'')+' aria-selected=""")
r("DNO={id:LAST.id,k:b.getAttribute('data-dn')};vib(8);","DNO={id:LAST.id,k:b.getAttribute('data-dn')};if(DNO.k==='a')DNA=LAST.id;vib(8);")
r("DNM=null;\nfunction dnKey","DNM=null,DNA='';\nfunction dnKey")
r("bar.className='dnb';","bar.className='dnb'+(ks.length>4?' n5':'');")
css=''.join(open(D+'amico.css',encoding='utf8').read().splitlines());assert '"' not in css and '\\' not in css
k=".v3ok.dnt.j3>.dnb button{min-height:38px}";r(k,k+css)
open(sys.argv[2],'w',newline='',encoding='utf8').write(s)
