# N-12: nella pagina Rete «N nuovi oggi» e quanti invitati hanno comprato nell'ultimo mese, gli stessi numeri dell'app. Solo numeri, nessun nome.
# Uso: build_n12.py client_src client_dst worker_src worker_dst   (partenza: client wk258, worker wk257t)
# Serve la porta /site-network con `active` e `newToday` (five, N-12). Con la porta di prima i due dati mancano e la pagina resta com'è: mai zero inventato.
import sys
def patch(src,dst,prs):
    s=open(src,newline='').read()
    for a,b in prs:
        assert s.count(a)==1,(s.count(a),a[:120]);s=s.replace(a,b)
    open(dst,'w',newline='').write(s)
T={'fr':("{n} invitées par vous","{n} ont acheté au cours du dernier mois","1 a acheté au cours du dernier mois","{n} nouvelles aujourd’hui","1 nouvelle aujourd’hui"),
'it':("{n} invitate da te","{n} hanno comprato nell’ultimo mese","1 ha comprato nell’ultimo mese","{n} nuove oggi","1 nuova oggi"),
'en':("{n} invited by you","{n} bought in the last month","1 bought in the last month","{n} new today","1 new today"),
'nl':("{n} door jou uitgenodigd","{n} kochten in de laatste maand","1 kocht in de laatste maand","{n} nieuw vandaag","1 nieuw vandaag")}
client=[("iv:'"+iv+"',","iv:'"+iv+"',ac:'"+ac+"',a1:'"+a1+"',nw:'"+nw+"',n1:'"+n1+"',") for iv,ac,a1,nw,n1 in T.values()]
client+=[("esc(v.invited===1?t.i1:t.iv.replace('{n}',rtN(v.invited)))+'</small></span></div>",
 "esc(v.invited===1?t.i1:t.iv.replace('{n}',rtN(v.invited)))+(v.active===undefined?'':'<br>'+esc(v.active===1?t.a1:t.ac.replace('{n}',rtN(v.active))))+'</small></span>'+(v.newToday?'<em style=\"margin-left:auto;flex:none;max-width:92px;padding:5px 9px;border-radius:11px;border:1px solid #2ee59d;color:#2ee59d;font-style:normal;font-weight:800;font-size:12.5px;line-height:1.15;text-align:center\">'+esc(v.newToday===1?t.n1:t.nw.replace('{n}',rtN(v.newToday)))+'</em>':'')+'</div>")]
patch(sys.argv[1],sys.argv[2],client)
patch(sys.argv[3],sys.argv[4],[("invited:n(j.invited),levels:j.levels.map(n)","invited:n(j.invited),...(Number.isSafeInteger(j.active)?{active:n(j.active)}:{}),...(Number.isSafeInteger(j.newToday)?{newToday:n(j.newToday)}:{}),levels:j.levels.map(n)")])
