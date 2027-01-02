# Sopra offerta/: la pagina sa dire «già presa oggi»; e un «Prendili» toccato mentre YouFive risponde «non lo conosco» non si perde. Uso: build_server.py src dst
import sys
s=open(sys.argv[1],newline='',encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
r("return SOJ({ok:true,on:true,left:0,t:(await soPrize(env,test)).left>0,l:[]});","return SOJ({ok:true,on:true,left:0,had:true,t:(await soPrize(env,test)).left>0,l:[]});")
r(" else{const keep=res.replace(/^already:/,'credited:');"," /* «none» vale solo se il cliente non ha toccato «Prendili» nel frattempo: altrimenti si richiede, questa volta con la sua email. */\n else if(/^none/.test(res)&&!((await env.DB.prepare('UPDATE site_orders SET passts=NULL,pass=?1 WHERE id=?2 AND test=?3 AND COALESCE(pts,0)=?4').bind(res,id,test,o.pts||0).run()).meta.changes>0)){await env.DB.prepare('UPDATE site_orders SET passts=NULL WHERE id=?1 AND test=?2').bind(id,test).run();return soPass(env,id,test);}\n else{const keep=res.replace(/^already:/,'credited:');")
open(sys.argv[2],'w',newline='',encoding='utf8').write(s)
