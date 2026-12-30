# R1030 (30/12/2026): l'ora accettata dal cliente si vede ovunque, col suo giorno.
# Nel database «ptime» resta HH:MM (è ciò che YouFive accetta). Quando l'ora esce verso Office e cliente, ptDay le rimette davanti
# il giorno dello slot («31/12 »): così scheda, ordine della lista, ritardi, stampa, messaggi e pagina del cliente leggono la stessa ora.
# Uso: build_c4.py src dst. Vale per qualsiasi versione del worker, sito vero o prova.
import sys
src,dst=sys.argv[1:3];s=open(src,newline='',encoding='utf8').read()
def r(a,b,n):
    global s
    assert s.count(a)==n,(s.count(a),a);s=s.replace(a,b)
# server
r("async function soStatus(env,u,req){","const ptDay=o=>{const d=/^\\d\\d\\/\\d\\d /.exec(o.slot||'');return d&&/^\\d\\d:\\d\\d$/.test(o.ptime||'')?d[0]+o.ptime:o.ptime;};\nasync function soStatus(env,u,req){",1)
r("return SOJ({ok:true,...r,h:hs","return SOJ({ok:true,...r,ptime:ptDay(r),h:hs",1)
r("rows,pause:st.pause","rows:rows.map(o=>({...o,ptime:ptDay(o)})),pause:st.pause",1)
# Office, italiano e francese
r("function waCust(o,st,pt){","function waCust(o,st){",2)
r(".replace('{pt}',pt||o.ptime||'').replace('{t}',o.slot&&o.slot!=='asap'?(' · '+o.slot):'')",".replace('{pt}',o.ptime||'').replace('{t}',o.ptime||(o.slot&&o.slot!=='asap')?' · '+(o.ptime||o.slot):'')",2)
r("if(time)o.ptime=time;","if(time)o.ptime=((/^\\\\d\\\\d\\\\/\\\\d\\\\d /.exec(o.slot||'')||[''])[0])+time;",2)
r("const w=o&&waCust(o,st,time);","const w=o&&waCust(o,st);",2)
open(dst,'w',newline='',encoding='utf8').write(s)
