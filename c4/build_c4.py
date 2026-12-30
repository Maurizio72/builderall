# R1030 (30/12/2026): nel messaggio «confermato» l'ora è quella accettata dal cliente (ptime), non quella chiesta all'inizio (slot).
# Uso: build_c4.py src dst. Vale per qualsiasi versione del worker, sito vero o prova. Tocca solo waCust, Office italiano e francese.
import sys
src,dst=sys.argv[1:3];s=open(src,newline='',encoding='utf8').read()
A=".replace('{t}',o.slot&&o.slot!=='asap'?(' · '+o.slot):'')"
# ptime è solo HH:MM: se l'ordine è per un altro giorno, il giorno («31/12 ») resta quello dello slot.
B=".replace('{t}',o.ptime?' · '+((/^\\\\d\\\\d\\\\/\\\\d\\\\d /.exec(o.slot||'')||[''])[0]+o.ptime):o.slot&&o.slot!=='asap'?(' · '+o.slot):'')"
assert s.count(A)==2,s.count(A)
open(dst,'w',newline='',encoding='utf8').write(s.replace(A,B))
