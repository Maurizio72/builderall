# Aggiunte SOLO del sito di prova (YouFive finto) per I-35-b: il cliente inventato è già sponsor oppure no (kvp sim_sp). Uso: build_prova21.py src dst
import sys
src,dst=sys.argv[1:3];s=open(src,newline='').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("invite:'https://invito.fivex5.app/ref/PROVA-LUCA',needsProfile:false,","...((await kvG('sim_sp'))==='1'?{invite:'https://invito.fivex5.app/ref/PROVA-LUCA',missing:[]}:{invite:null,missing:['phone']}),phoneOpen:false,needsProfile:false,")
r("if(R.invite&&m&&(n>=R.invite","if(R.invite&&m&&(await kvG('sim_sp'))==='1'&&(n>=R.invite")
r("await kvS('sim_fr','null');","await kvS('sim_fr','null');await kvS('sim_sp',u.searchParams.get('s')==='1'?'1':'0');")
r('<button id="g">Svuota il telefono e comincia</button><script>document.getElementById("g").onclick=async function(){this.textContent="…";','<button id="g">Comincia: non ancora sponsor</button><br><br><button id="h">Comincia: già sponsor, con il suo link</button><script>document.getElementById("g").onclick=document.getElementById("h").onclick=async function(){var sp=this.id==="h";this.textContent="…";')
r('await fetch("/nuovo",{method:"POST"})','await fetch("/nuovo?s="+(sp?1:0),{method:"POST"})')
open(dst,'w',newline='').write(s)
