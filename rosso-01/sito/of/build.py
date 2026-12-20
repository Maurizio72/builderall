# Uso: cd rosso-01/sito/of && python3 build.py  → aggiorna worker.new.js (il Worker completo). Serve Node con il pacchetto typescript (npm i typescript) per la versione francese dell'Office.
import json,re
body=open('office_body.html').read()
import subprocess;subprocess.run(['node','i18n/build_fr.cjs'],check=True)
css=open('office.css').read();js=open('office.js').read();jsfr=open('i18n/office.fr.js').read();bodyfr=open('i18n/office_body.fr.html').read()
open('consts.js','w').write('const OFFICE_CSS='+json.dumps(css,ensure_ascii=False)+';\nconst OFFICE_BODY='+json.dumps(body,ensure_ascii=False)+';\nconst OFFICE_JS='+json.dumps(js,ensure_ascii=False)+';\nconst OFFICE_BODY_FR='+json.dumps(bodyfr,ensure_ascii=False)+';\nconst OFFICE_JS_FR='+json.dumps(jsfr,ensure_ascii=False)+';\n')
w=open('worker.new.js').read()
a=w.index('const OFFICE_CSS=');b=w.index('function officeFr(')
w=w[:a]+open('consts.js').read()+w[b:]
a=w.index('/* ===== ROSSO OFFICE v2 — server ===== */')
w=w[:a]+open('srv.js').read()
open('worker.new.js','w').write(w)
