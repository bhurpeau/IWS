#!/usr/bin/env python3
"""CS8.2 - vue appariée FR/EN par alignement de squelettes (outil de lecture, pas un contrôle).
usage: cs8_paires.py FICHIER_REL [debut fin]   (lignes FR)"""
import sys, re, subprocess, difflib
REPO=subprocess.run(["git","rev-parse","--show-toplevel"],capture_output=True,text=True).stdout.strip()
def show(c,p): return subprocess.run(["git","-C",REPO,"show",f"{c}:{p}"],capture_output=True,check=True).stdout.decode().split("\n")
rel=sys.argv[1]
fr=show("461e28e","Volume_I/"+rel); en=show("84dd55a","Volume_I/_EN_/"+rel)
def sk(l):
    m=re.findall(r"\\[a-zA-Z@]+|[{}\[\]()^_=<>+\-*/|0-9]|\\\(|\\\)",l)
    return "".join(m)
sm=difflib.SequenceMatcher(None,[sk(l) for l in fr],[sk(l) for l in en],autojunk=False)
a=int(sys.argv[2]) if len(sys.argv)>2 else 1; b=int(sys.argv[3]) if len(sys.argv)>3 else len(fr)
out=[]
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if i2<a and i1<a-1: continue
    if i1>b: break
    if tag=="equal":
        for k in range(i2-i1):
            i=i1+k;j=j1+k
            if i+1<a or i+1>b: continue
            f,e=fr[i],en[j]
            if f==e: out.append(f"{i+1}/{j+1}= {f}" if f.strip() else "")
            else: out.append(f"{i+1}F {f}\n{j+1}E {e}")
    else:
        for i in range(i1,i2):
            if a<=i+1<=b: out.append(f"{i+1}F {fr[i]}")
        for j in range(j1,j2): out.append(f"{j+1}E {en[j]}")
print("\n".join(x for x in out if x))
