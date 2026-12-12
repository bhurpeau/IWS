#!/usr/bin/env python3
"""CS8.1 - contrôle indépendant des empreintes des manifestes contre les objets Git."""
import hashlib, subprocess, sys, re
REPO = sys.argv[1]
def git(*a): return subprocess.run(["git","-C",REPO,*a],capture_output=True,check=True).stdout
def blob(commit, path):
    try: return hashlib.sha256(git("show", f"{commit}:{path}")).hexdigest()
    except subprocess.CalledProcessError: return None
def wt(path):
    try: return hashlib.sha256(open(f"{REPO}/{path}","rb").read()).hexdigest()
    except FileNotFoundError: return None
def check(manifest_commit, manifest_path, commits):
    txt = git("show", f"{manifest_commit}:{manifest_path}").decode()
    entries = re.findall(r"^([0-9a-f]{64})  (\S+)$", txt, re.M)
    print(f"== {manifest_path} @ {manifest_commit} : {len(entries)} entrées")
    for h, p in entries:
        if p.startswith("/"): print(f"  [chemin absolu non vérifiable par Git] {p} {h[:12]}"); continue
        res = {c: (blob(c,p)==h) for c in commits}
        w = wt(p)==h
        flag = "OK" if all(res.values()) and w else "ECART"
        print(f"  {flag} {p} " + " ".join(f"{c}={'=' if v else '≠'}" for c,v in res.items()) + f" arbre={'=' if w else '≠'}")
    # fichiers de la référence absents du manifeste
    return entries
fr = check("f8f3739","audits/CS/CS6/reference_CS7/MANIFESTE_FR.txt",["461e28e","f8f3739","5382363"])
en = check("5382363","audits/CS/CS7/CS7c/reference_CS8/MANIFESTE_EN.txt",["84dd55a","5382363"])
# exhaustivité : tous les fichiers de Volume_I (hors _EN_) et de _EN_ sont-ils dans les manifestes ?
frset={p for _,p in fr}; enset={p for _,p in en}
for c,prefix,s,excl in (("461e28e","Volume_I/",frset,"Volume_I/_EN_/"),("84dd55a","Volume_I/_EN_/",enset,None)):
    files=git("ls-tree","-r","--name-only",c,prefix).decode().split()
    miss=[f for f in files if (excl is None or not f.startswith(excl)) and f not in s]
    print(f"== exhaustivité {prefix}@{c}: {len(files)} fichiers suivis ; hors manifeste : {miss}")
