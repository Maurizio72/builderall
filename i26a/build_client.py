# I-26-a · carrello su telefono (1/1/2027). Uso: build_client.py src dst (dopo inviato)
import sys
s=open(sys.argv[1],newline='',encoding='utf8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:110]);s=s.replace(a,b)
# punto 1: a 320 px il numero si legge tutto anche mentre si scrive (il carattere resta 16: sotto, l'iPhone ingrandisce la pagina)
r('.v3ok.dnt{display:flex!important;','@media(max-width:345px){.v3co .v3l1:has(.v3tel) .v3lb{font-size:11.5px;padding-right:4px}.v3co .v3l1 .v3tel i{padding:0 5px}.v3co .v3l1 .v3tel input{padding-left:4px!important;padding-right:2px!important}}.v3ok.dnt{display:flex!important;')
# punto 4: se l'invio dura più di 3 secondi il tasto lo dice, mentre la barra continua ad avanzare
r("cErr('');SENDING=true;var was=false;","cErr('');SENDING=true;setTimeout(function(){var e=SENDING&&b.isConnected&&b.classList.contains('go')&&b.querySelector('span');if(e)e.textContent=({fr:'Encore un instant…',it:'Ancora un attimo…',en:'Just a moment…',nl:'Nog even…'})[L()]||'Encore un instant…';},3000);var was=false;")
open(sys.argv[2],'w',newline='',encoding='utf8').write(s)
