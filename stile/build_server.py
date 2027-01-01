# /franchising e le pagine per Google (pizza-nivelles…) prendevano il primo <style> della home: da quando in cima c'è quello dell'attesa, uscivano senza stile. Ora prendono lo stile vero, il più lungo. Uso: build_server.py src dst
import sys
s=open(sys.argv[1],newline='',encoding='utf8').read()
a="const st=(h.match(/<style>[\\s\\S]*?<\\/style>/)||[''])[0];";assert s.count(a)==1,s.count(a)
s=s.replace(a,"const st=(h.match(/<style>[\\s\\S]*?<\\/style>/g)||['']).reduce((a,b)=>b.length>a.length?b:a);/* il primo è quello dell'attesa: serve lo stile vero */")
open(sys.argv[2],'w',newline='',encoding='utf8').write(s)
