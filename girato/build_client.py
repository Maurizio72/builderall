# Telefono girato (schermo basso e largo): nel carrello il tasto per andare avanti finiva sotto il bordo e non si poteva scorrere. Ora scorre tutto il carrello. Uso: build_client.py src dst
import sys
s=open(sys.argv[1],newline='',encoding='utf8').read()
css="@media(max-height:430px) and (min-width:500px){#v3cart:not(:has(.v3ok)){overflow-y:auto!important}#v3cart:not(:has(.v3ok))>.v3cb{flex:none!important;overflow:visible!important}}"
e=s.rindex("document.head.appendChild(s);})();");e+=len("document.head.appendChild(s);})();");assert 'v3gir' not in s
s=s[:e]+"\n(function(){var s=document.createElement('style');s.id='v3gir';s.textContent=\""+css+"\";document.head.appendChild(s);})();"+s[e:]
open(sys.argv[2],'w',newline='',encoding='utf8').write(s)
