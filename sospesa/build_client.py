# RUOTA SOSPESA (Maurizio, 2/1/2027 17:43) e ritocchi del carrello. Il disegno vecchio si toglie, non si nasconde. Uso: build_client.py src dst, dal repo
import sys,json
s=open(sys.argv[1],newline='',encoding='utf8').read();T=lambda p:open(p,encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
q=lambda p:json.dumps(''.join(T(p).split('\n')),ensure_ascii=False)[1:-1]
r(q('n23-punti/ruota.css'),q('sospesa/ruota.css'))
def js(p):
    t=T(p);return t[:t.index('/* A ordine inviato: cosa si è preso')]
r(js('n23-punti/ruota.js'),js('sospesa/ruota.js'))
GIA={'fr':'Offre du jour déjà prise, elle revient demain','it':'Offerta di oggi già presa, torna domani','en':'Today’s offer already taken, back tomorrow','nl':'Aanbieding van vandaag al genomen, morgen terug'}
i=s.index('var PDT={');a=s.index('{',i);o,e=json.JSONDecoder().raw_decode(s[a:])
for l in o:o[l]['gia']=GIA[l]
s=s[:a]+json.dumps(o,ensure_ascii=False)+s[a+e:]
r("""(pdHas()?'<div id="v3pdh"></div>':sug.length""","""(pdGia()?'<p class="v3gia" role="status">⭐ '+esc(pdT().gia)+'</p>':'')+(pdHas()?'<div id="v3pdh"></div>':sug.length""")
r("if(ok&&$3('v3pdh')){var z=13;","if(ok&&($3('v3pdh')||document.querySelector('.v3gia'))){var z=13;")
r('"fr": ["Déjà un compte ?"','"fr": ["Déjà un compte\u00a0?"')
open(sys.argv[2],'w',newline='',encoding='utf8').write(s)
