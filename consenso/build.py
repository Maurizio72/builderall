# Consenso (574, 28/12/2026): pagine /pizza e contatore Cloudflare. Uso: build.py src dst
import sys
s=open(sys.argv[1],newline='').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
TAG='<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon=\\\'{"token":"fa9e00cc94c94dac834916dee02ac78c"}\\\'></script>'
r(TAG,"'+BEAC+'")
# Il contatore Cloudflare parte solo se la scelta salvata è «Accetta» (stessa durata di rossoCk: 180 giorni).
r("const HEADCK=","""/* Contatore Cloudflare (574): si carica solo con «Accetta» già scelto. La pagina principale lo porta nel suo HTML: beacOff lo sostituisce all'uscita. */
const CKOK="function ckOk(){try{var v=(localStorage.getItem('rosso_ck')||'').split(':');return v[0]==='y'&&Date.now()-(+v[1]||0)<15552e6;}catch(e){return false;}}";
const BEAC='<script>(function(){'+CKOK+"if(!ckOk())return;var s=document.createElement('script');s.defer=true;s.src='https://static.cloudflareinsights.com/beacon.min.js';s.setAttribute('data-cf-beacon','{\\"token\\":\\"fa9e00cc94c94dac834916dee02ac78c\\"}');document.head.appendChild(s);})();</script>";
const beacOff=h=>h.replace(/<script\\b[^>]*static\\.cloudflareinsights\\.com\\/beacon\\.min\\.js[^>]*><\\/script>/g,()=>BEAC);
const HEADCK=""")
r("OUT=lkHtml(","OUT=beacOff(lkHtml(")
i=s.index("OUT=beacOff(lkHtml(")+len("OUT=beacOff(lkHtml");d=0
for j in range(i,len(s)):
    d+=(s[j]=='(')-(s[j]==')')
    if d==0:break
s=s[:j+1]+')'+s[j+1:]
# Pagine di ingresso degli annunci: la scelta si guarda a ogni invio, così vale anche se cambia a pagina aperta.
r("var sid=Math.random().toString(36).slice(2,10)+Date.now().toString(36),q=new URLSearchParams(location.search),t0=Date.now(),ended='',ref='';","${CKOK}function inv(o){if(ckOk())try{navigator.sendBeacon('/a',JSON.stringify(o))}catch(_){}}\nvar sid=Math.random().toString(36).slice(2,10)+Date.now().toString(36),q=new URLSearchParams(location.search),t0=Date.now(),ended='',ref='';")
r(".slice(0,80)};try{navigator.sendBeacon('/a',JSON.stringify(o))}catch(_){}}",".slice(0,80)};inv(o);}")
r("try{navigator.sendBeacon('/a',JSON.stringify({t:'e',sid:sid,y:'click',k:y,v:Math.round((Date.now()-t0)/1000),pos:'landing',item:'${z?esc(z.n):''}',bid:c||y+'_landing'}))}catch(_){}","inv({t:'e',sid:sid,y:'click',k:y,v:Math.round((Date.now()-t0)/1000),pos:'landing',item:'${z?esc(z.n):''}',bid:c||y+'_landing'});")
r("return new Response(F,{headers:HD});","return new Response(beacOff(F),{headers:HD});")
open(sys.argv[2],'w',newline='').write(s)
