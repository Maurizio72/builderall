# «Invita un amico» dopo l'ordine: «WhatsApp» usciva dal tasto sui telefoni da 360 px. L'ultimo tasto usa la parola corta. Uso: build_client.py src dst
import sys
s=open(sys.argv[1],newline='',encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
r("k('cp','🔗',u?a.c:t.c,'')","k('cp','🔗',t.c,'')")
r("var o=b.querySelector('u')||b;o.textContent=faT().k;setTimeout(function(){if(o.isConnected)o.textContent=faT().c;},2200);","var o=b.querySelector('u')||b,w=o.textContent;if(w===faT().k)return;o.textContent=faT().k;setTimeout(function(){if(o.isConnected)o.textContent=w;},2200);")
open(sys.argv[2],'w',newline='',encoding='utf8').write(s)
