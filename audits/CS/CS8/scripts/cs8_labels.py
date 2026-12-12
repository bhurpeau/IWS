#!/usr/bin/env python3
"""CS8.1 - comparaison indépendante des labels (main.aux), citations, DOI."""
import re, sys
def aux(path):
    labs={}
    for l in open(path,encoding="utf-8",errors="replace"):
        m=re.match(r"\\newlabel\{([^}]*)\}\{\{(.*?)\}\{(.*?)\}",l)
        if m and not m.group(1).endswith("@cref"): labs[m.group(1)]=(m.group(2),m.group(3))
    cites=set(re.findall(r"\\citation\{([^}]*)\}",open(path,encoding="utf-8",errors="replace").read()))
    cites={c for x in cites for c in x.split(",")}
    return labs,cites
fr,cfr=aux(sys.argv[1]); en,cen=aux(sys.argv[2])
print("labels FR",len(fr),"EN",len(en))
print("absents EN",sorted(set(fr)-set(en))); print("en plus EN",sorted(set(en)-set(fr)))
diff=[(k,fr[k][0],en[k][0]) for k in fr if k in en and fr[k][0]!=en[k][0]]
print("numéros imprimés différents",len(diff),diff[:20])
print("citations FR",len(cfr),"EN",len(cen),"diff",cfr^cen)
for log in sys.argv[3:5]:
    t=open(log,encoding="utf-8",errors="replace").read()
    print(log.split('/')[-4], "undefined refs:",len(re.findall(r"Reference .* undefined",t)),"undefined cit:",len(re.findall(r"Citation .* undefined",t)), "multiply defined:",len(re.findall(r"multiply defined",t)))
def dois(bbl): return sorted(set(re.findall(r"(10\.\d{4,9}/[^\s}]+)",open(bbl).read())))
a=dois(sys.argv[5]); b=dois(sys.argv[6]); print("DOI FR",len(a),"EN",len(b),"identiques",a==b); print("\n".join(a))
