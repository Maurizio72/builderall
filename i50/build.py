#!/usr/bin/env python3
"""I-50 · Le correzioni chieste dall'ispettore l'1/1/2027 alle 01:16 prima di pubblicare wk338.
1. Accessibilità, «La sala»: resta solo la parola di Maurizio (la sala è accessibile). Via la frase sul bagno, nelle quattro lingue.
3. «Da dove parte il menu» NON cambia: in banco() ctx non esiste, passarlo rompe la scheda (n24: 7 prove rosse su 10); senza, fvLoad aspetta la lettura invece di farla dopo, e la scheda va (10/10).
Uso: python3 i50/build.py <src> <dst>"""
import sys
def one(s,a,b):
    assert s.count(a)==1,(s.count(a),a);return s.replace(a,b)
src,dst=sys.argv[1:];s=open(src,encoding='utf8').read()
for x in (" Les toilettes ne sont pas équipées pour les personnes en fauteuil roulant."," Il bagno non è attrezzato per chi è in sedia a rotelle."," The toilet is not equipped for wheelchair users."," Het toilet is niet uitgerust voor rolstoelgebruikers."):s=one(s,x,'')
open(dst,'w',encoding='utf8').write(s)
