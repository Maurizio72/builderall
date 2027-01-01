# «Commande envoyée» in una videata (1/1/2027). Uso: build_client.py src dst (dopo punti-qui)
import sys,os
D=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(sys.argv[1],newline='',encoding='utf8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:110]);s=s.replace(a,b)
css=''.join(open(D+'inviato.css',encoding='utf8').read().splitlines());assert '"' not in css and '\\' not in css
r("function renderDone(){doneDraw();bndPaint();grLoad(LAST);}","function renderDone(){doneDraw();bndPaint();grLoad(LAST);dnFit();}\n"+open(D+'inviato.js',encoding='utf8').read())
r("if(CS==='check')ckFit();if(CS==='info')","if(CS==='check')ckFit();if(CS==='done')dnFit();if(CS==='info')")
r("Facebook et Instagram ?'","Facebook et Instagram\u00a0?'")
# lo stile va dopo tutti gli altri della pagina
e=s.rindex("document.head.appendChild(s);})();");e+=len("document.head.appendChild(s);})();")
s=s[:e]+"\n(function(){var s=document.createElement('style');s.id='v3dnf';s.textContent=\""+css+"\";document.head.appendChild(s);})();"+s[e:]
open(sys.argv[2],'w',newline='',encoding='utf8').write(s)
