# N-16 (29/12/2026, Maurizio): «face impedisce la publicazione con domini nel testo». Uso: build_n16.py src dst. Solo worker.
import sys
s=open(sys.argv[1],newline='').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("👉 Commandez en un clic : rossopizzeria.be/fb","👉 Commandez en ligne : l’adresse est sur la photo · ☎️ 067 84 40 07",2)
r("{appel} rossopizzeria.be\\n📍","{appel} notre site · ☎️ 067 84 40 07\\n📍",2)
r('\\"dup\\": \\"Questo post','\\"dom\\": \\"Facebook blocca gli indirizzi dei siti nel testo: toglilo. Sulla foto può restare.\\", \\"dup\\": \\"Questo post')
i=s.index('const OFFICE_JS_FR="');j=s.index('\\"dup\\": \\"',i)
s=s[:j]+'\\"dom\\": \\"Facebook bloque les adresses de sites dans le texte : retirez-la. Sur la photo, elle peut rester.\\", '+s[j:]
r("const socPut=(env,tt,c)=>","""/* Facebook rifiuta i testi con un dominio (29/12/2026): non si mettono in coda. L'indirizzo sta sull'immagine. */
const socDom=t=>/https?:\\/\\/|\\bwww\\.|(?<![\\p{L}\\d])[\\p{L}\\d][\\p{L}\\d-]*\\.(?:be|com|fr|it|eu|net|org|app|shop|dev|io|link|me|co|ly|page|site|online)(?![\\p{L}\\d])/iu.test(t);
const socPut=(env,tt,c)=>""")
# testi del tiramisù già salvati con l'indirizzo dentro
r("return {...socN,...c,tira:{...socN.tira,...(c.tira||{})}};}","const t={...socN.tira,...(c.tira||{})};for(const k of ['win','no'])t[k]=String(t[k]).replace(/ rossopizzeria\\.be(?:\\/\\w+)?(?![\\w.])/g,' notre site · ☎️ 067 84 40 07');return {...socN,...c,tira:t};}")
r("if(e)return no(e);if(!m)return no('media');if(!/^","if(e)return no(e);if(b.fb===true&&socDom(x))return no('dom');if(!m)return no('media');if(!/^")
r("e=bad(x);if(e)return no(e);if(k==='win'","e=bad(x);if(e)return no(e);if(socDom(x))return no('dom');if(k==='win'")
# ultima porta: un post già in coda con un dominio non parte verso Facebook
r("if(!c.p){await socSet(env,o,o.st,{nx:now+3e5","if(o.net==='fb'&&o.st==='wait'&&socDom(p.text||'')){await socSet(env,o,'err',{err:'Facebook blocca gli indirizzi dei siti nel testo: rifai il post senza'});continue;}if(!c.p){await socSet(env,o,o.st,{nx:now+3e5")
open(sys.argv[2],'w',newline='').write(s)
