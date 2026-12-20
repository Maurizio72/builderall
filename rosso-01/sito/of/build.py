# Uso: cd rosso-01/sito/of && python3 build.py  → aggiorna worker.new.js (il Worker completo)
import json,re
body=open('office_body.html').read()
css=open('office.css').read();js=open('office.js').read()
open('consts.js','w').write('const OFFICE_CSS='+json.dumps(css,ensure_ascii=False)+';\nconst OFFICE_BODY='+json.dumps(body,ensure_ascii=False)+';\nconst OFFICE_JS='+json.dumps(js,ensure_ascii=False)+';\n')
w=open('worker.new.js').read()
a=w.index('const OFFICE_CSS=');b=w.index('function bancoPage(){')
w=w[:a]+open('consts.js').read()+w[b:]
a=w.index('/* ===== ROSSO OFFICE v2 — server ===== */')
w=w[:a]+open('srv.js').read()
open('worker.new.js','w').write(w)
