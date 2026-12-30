#!/usr/bin/env python3
"""Pronta per il sito vero: wk/<online>.js + N-30 B+C+A + N-30 E+F. Uso: python3 n30e/compone.py wk314.js wk316.js"""
import sys;sys.path[:0]=['/home/claude/rosso-media/wk','/home/claude/rosso-media/n30e']
import n30b_build as B, build as E
open('/home/claude/rosso-media/wk/'+sys.argv[2],'w').write(E.srv(B.srv(sys.argv[1])))
