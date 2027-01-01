# I caratteri dal nostro sito. Uso: build_server.py src dst (va per ultimo)
import sys,os
D=os.path.dirname(os.path.abspath(__file__));s=open(sys.argv[1],newline='',encoding='utf8').read()
a="async function route(req,env,ctx){return lgPut(new URL(req.url),await route0(req,env,ctx));}"
assert s.count(a)==1 and 'cfHtml' not in s
s=s.replace(a,open(D+'/server.js',encoding='utf8').read()+"async function route(req,env,ctx){const u=new URL(req.url);if(/^\\/f\\/[a-z0-9-]+\\.woff2$/.test(u.pathname)&&req.method==='GET')return cfFile(env,u.pathname);return lgPut(u,await cfOut(await route0(req,env,ctx)));}")
open(sys.argv[2],'w',newline='',encoding='utf8').write(s)
