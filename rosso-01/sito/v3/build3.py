# Uso: cd rosso-01/sito/v3 && python3 build3.py  → scrive v3.js e t.html (pagina di prova locale)
s=open('v2.js').read();a=s.find('var ORD=');b=s.find('var css=')
seg=s[a:b]
body=open('v3body.js').read()
import json
out="/* ROSSO sito v3 — app a schermate */\n(function(){if(window.__v3)return;window.__v3=1;\nvar CSS_STAGE="+json.dumps(open('stage3.css').read(),ensure_ascii=False)+";\n"+seg+body+"\n})();\n"
open('v3.js','w').write(out)
h=open('home.html').read()
h=h.replace('<script src="/img/v2js.png?v=9" defer></script>','<script src="v2.js" defer></script><script src="v3.js" defer></script>',1)
import re
h=re.sub(r'<link[^>]+fonts.googleapis[^>]*>','',h)
open('t.html','w').write(h)
print(len(out))
