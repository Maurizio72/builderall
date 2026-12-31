# N-21 lato pagina cliente. Uso: build_client.py src dst  (base wk309 = pagina di prova online)
import sys,json,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import testi as X
s=open(sys.argv[1],newline='',encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
j=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
S={'fr':['Contact','Questions','Allergènes','Horaires','Votre avis','Conditions','Vie privée','Cookies','Règlements','Accessibilité'],'it':['Contatti','Domande','Allergeni','Orari','Opinione','Condizioni','Privacy','Cookie','Regolamenti','Accessibilità'],'en':['Contact','Questions','Allergens','Hours','Your view','Terms','Privacy','Cookies','Rules','Accessibility'],'nl':['Contact','Vragen','Allergenen','Uren','Je mening','Voorwaarden','Privacy','Cookies','Regels','Toegankelijk']}
i=s.index("function fFoot(t){");e=s.index("\nfunction fPref(){",i)
s=s[:i]+"var LGF="+j(S)+""";
function fFoot(t){var a=LGF[L()]||LGF.fr,go=['foot','faq','@i/allergenes','visite','@i/avis','@i/conditions','@pv','@i/cookies','@i/reglements','@i/accessibilite'],g2=['esprit','segreti','rec','tre','faq','club','rejoindre'],b=function(x,n){return '<button type="button" data-fg="'+n+'">'+esc(x)+'</button>';},r=function(p,q){return '<div>'+a.slice(p,q).map(function(x,i){return b(x,go[p+i]);}).join('')+'</div>';};
 return '<div class="ff">'+r(0,5)+r(5,10)+'<div>'+t.f2.map(function(x,i){return g2[i]!=='faq'&&SEC[g2[i]]?b(x,g2[i]):'';}).join('')+'</div><p class="fl">Rosso Group SRL · TVA BE 1020.414.165 · © '+new Date().getFullYear()+'</p></div>';}"""+s[e:]
r(" else if(g==='@ck')go3('sub','pref');else go3('sub',g);});"," else if(g.indexOf('@i/')===0)location.href='/info/'+g.slice(3)+'?lang='+L();else go3('sub',g);});")
i=s.index(" else if(g==='@alg')sheet(");e=s.index("\n",i);s=s[:i]+s[e+1:]
r("else if(g==='@pv')window.open({fr:'/confidentialite',it:'/it/privacy',en:'/en/privacy',nl:'/nl/privacy'}[L()]||'/confidentialite','_blank','noopener');else if(g==='@reg')window.open('/regolamento-tiramisu','_blank','noopener');","else if(g==='@pv')location.href={fr:'/confidentialite',it:'/it/privacy',en:'/en/privacy',nl:'/nl/privacy'}[L()]||'/confidentialite';")
# scheda del prodotto: allergeni scritti dal locale; la telefonata resta dove mancano
r("+'<p class=\"al2\">'+esc(D3().allergT)+'</p><a class=\"v3b\" href=\"tel:'+TEL+'\">067 84 40 07</a>');}};","+algH(id)+'<a class=\"v3b\" href=\"tel:'+TEL+'\">067 84 40 07</a>');}};\nvar ALT="+j({k:[v['has'],v['i'].split('. ',1)[1]] for k,v in X.AL.items()})+""";
function algH(id){var a=SO&&SO.alg&&SO.alg[String(id).split('~')[0]],l=a&&(a[L()]||a.fr),t=ALT[L()]||ALT.fr;return l&&l.length?'<div class="alg"><b>'+esc(t[0])+'</b>'+l.map(function(x){return '<i>'+esc(x)+'</i>';}).join('')+'</div><p class="al2">'+esc(t[1])+'</p>':'<p class="al2">'+esc(D3().allergT)+'</p>';}""")
# banda cookie: «Impostazioni» accanto a «Dettagli»; i due bottoni restano uguali
r("rel=\"noopener\">'+esc(t[1])+'</a></span><div><button type=\"button\" data-ck=\"n\">'","rel=\"noopener\">'+esc(t[1])+'</a> · <a href=\"/info/cookies?lang='+L()+'\">'+esc(CKI[L()]||CKI.fr)+'</a></span><div><button type=\"button\" data-ck=\"n\">'")
r("function ckT(){return CKC[L()]||CKC.fr;}","var CKI="+j({k:v['s'] for k,v in X.CK.items()})+",CKP21="+j({k:v['st'][2] for k,v in X.CK.items()})+";function ckT(){return CKC[L()]||CKC.fr;}")
r("var t=ckT(),g=rossoCk.get();return '<div class=\"rw\">","var t=ckT(),g=rossoCk.raw?rossoCk.raw():rossoCk.get();return '<div class=\"rw\">")
r("esc(g==='y'?t[4]:g==='n'?t[5]:t[6])","esc(g==='y'?t[4]:g==='n'?t[5]:g?CKP21[L()]||CKP21.fr:t[6])")
r("if(e.target.closest&&e.target.closest('#v3ckb'))ckAsk(true);","if(e.target.closest&&e.target.closest('#v3ckb'))location.href='/info/cookies?lang='+L();")
s=s.rstrip('\n')+"""
(function(){var s=document.createElement('style');s.id='v3n21';s.textContent="#v3more .ff .fl{margin:4px 0 0;text-align:center;color:#8b94a1;font:500 10.5px/1.3 Inter,system-ui,sans-serif}.alg{display:flex;flex-wrap:wrap;justify-content:center;gap:6px;align-items:center;margin:10px 0}.alg b{width:100%;font-size:.9rem}.alg i{font-style:normal;font-weight:700;font-size:.9rem;padding:6px 11px;border-radius:999px;border:1px solid #5b8dff;background:rgba(91,141,255,.16);color:#fff}";document.head.appendChild(s);})();
"""
open(sys.argv[2],'w',newline='',encoding='utf8').write(s)
