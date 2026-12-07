import sys, os, re, csv, collections, yaml
root = sys.argv[1]; out = sys.argv[2]
lots = []
for d in ("G07","G08","G09"):
    for f in sorted(os.listdir(os.path.join(root,"notations",d))):
        if f.endswith(".yaml") and "redactionnel" not in f:
            lots.append(os.path.join(root,"notations",d,f))
rows=[]
for p in lots:
    y=yaml.safe_load(open(p))
    lot=y["meta"]["lot"]
    for s in y.get("sites",[]):
        fi=s.get("fichier","")
        if not fi.startswith("Volume_I/"): continue
        rows.append(dict(lot=lot,id=s["id"],type=s.get("type",""),fichier=fi,ligne_base=s.get("ligne",""),
            avant=str(s.get("avant","") or ""),apres=str(s.get("apres","") or ""),
            decisions=";".join(map(str,s.get("decisions") or [])),contexte=str(s.get("contexte","") or "").replace("\n"," ")[:160]))
def en_path(fi): return os.path.join(root,"Volume_I","_EN_",fi[len("Volume_I/"):])
cache={}
def txt(p):
    if p not in cache: cache[p]=open(p,encoding="utf-8").read() if os.path.exists(p) else None
    return cache[p]
with open(os.path.join(out,"CS0_ecarts_EN_sites.csv"),"w",newline="",encoding="utf-8") as f:
    w=csv.writer(f,quoting=csv.QUOTE_ALL)
    w.writerow(["id_site_G0","lot","type","fichier_FR","ligne_base_G0","avant","apres","decisions_G0","contexte_FR","fichier_EN","forme_apres_presente_EN","controle_CS7"])
    for r in rows:
        e=en_path(r["fichier"]); t=txt(e)
        pres = "" if (t is None or not r["apres"]) else ("oui" if r["apres"] in t else "non")
        w.writerow([r["id"],r["lot"],r["type"],r["fichier"],r["ligne_base"],r["avant"],r["apres"],r["decisions"],r["contexte"],e.split("Volume_I/")[1],pres,"à contrôler site par site (contexte), pas de remplacement aveugle"])
# aggregate
agg=collections.OrderedDict()
for r in rows:
    k=(r["lot"],r["type"],r["avant"],r["apres"],r["decisions"])
    a=agg.setdefault(k,dict(n=0,files=collections.Counter()))
    a["n"]+=1; a["files"][os.path.basename(r["fichier"])]+=1
with open(os.path.join(out,"CS0_ecarts_EN_motifs.csv"),"w",newline="",encoding="utf-8") as f:
    w=csv.writer(f,quoting=csv.QUOTE_ALL)
    w.writerow(["lot","type","avant_FR_pre_G0","apres_FR_G0","decisions_G0","nb_sites_FR","fichiers_FR","occurrences_forme_avant_dans_EN_(indicatif)","occurrences_forme_apres_dans_EN"])
    for (lot,ty,av,ap,de),a in agg.items():
        nav=nap=0
        for fn in a["files"]:
            base = "Annexes/"+fn if fn.startswith("IWS_ANNEXE") else fn
            t=txt(os.path.join(root,"Volume_I","_EN_",base)) or ""
            if ty=="substitution" and av: nav+=t.count(av)
            if ap and ty=="substitution": nap+=t.count(ap)
        w.writerow([lot,ty,av[:120],ap[:120],de,a["n"],"; ".join(f"{k}:{v}" for k,v in a["files"].items()),nav if ty=="substitution" else "",nap if ty=="substitution" else ""])
tot=collections.Counter((r["lot"],r["type"]) for r in rows)
print(len(rows)); print(sorted(tot.items()))
print(collections.Counter(os.path.basename(r["fichier"]) for r in rows).most_common())
