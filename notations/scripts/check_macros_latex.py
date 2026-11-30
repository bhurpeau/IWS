#!/usr/bin/env python3
"""G0.6 — contrôle LaTeX des macros sémantiques sur des documents de test isolés (aucun manuscrit modifié).

1. Compile notations/latex/test_iws_notations.tex (généré) : chaque macro est comparée à sa notation cible
   (largeur, hauteur, profondeur) seule, en indice, en exposant, sous un accent et en contexte ; des témoins
   négatifs vérifient que le contrôle détecte une différence.
2. Compatibilité : document reprenant les définitions de macros du préambule du volume II (lues, non modifiées),
   chargées avant puis après iws-notations.sty.
Compilation dans un répertoire temporaire ; aucune sortie n'est écrite dans le dépôt.
Usage : .venv-g0/bin/python -I notations/scripts/check_macros_latex.py [--moteurs pdflatex,lualatex,xelatex]
Code de sortie : 0 si tous les contrôles passent ; 1 sinon ; 2 si aucun moteur n'est disponible.
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile

LATEX = 'notations/latex'
VOL2 = 'Volume_II/IWS_volume_II_classe_objets_transformations_v5_17.tex'


def macros_volume_II():
    txt = open(VOL2, encoding='utf-8').read()
    pre = txt[:txt.find('\\begin{document}')]
    return [l for l in pre.split('\n') if re.match(r'\s*\\(newcommand|DeclareMathOperator)', l)]


def compat_doc(avant):
    m = '\n'.join(macros_volume_II())
    sty = '\\usepackage{iws-notations}'
    corps = ('\\begin{document}\n$\\IWS,\\ \\X,\\ \\M,\\ \\Madm,\\ \\Sstruct,\\ \\Supp,\\ \\IWSRes,\\ \\IWSReal,\\ '
             '\\IWSObs,\\ X\\IWSEquiv Y,\\ \\IWSResp{X}{\\mathcal H}$\n\\end{document}\n')
    tete = '\\documentclass{article}\n\\usepackage{amsmath,amssymb}\n'
    return tete + (m + '\n' + sty if avant else sty + '\n' + m) + '\n' + corps


def compile_(moteur, dossier, nom):
    r = subprocess.run([moteur, '-interaction=nonstopmode', '-halt-on-error', nom], cwd=dossier,
                       capture_output=True, text=True, timeout=300)
    log = open(os.path.join(dossier, nom.replace('.tex', '.log')), encoding='utf-8', errors='replace').read()
    return r.returncode, log


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--moteurs', default='pdflatex,lualatex,xelatex')
    a = ap.parse_args()
    moteurs = [m for m in a.moteurs.split(',') if shutil.which(m)]
    if not moteurs:
        print('aucun moteur LaTeX disponible')
        return 2
    bad = 0
    with tempfile.TemporaryDirectory() as d:
        for f in os.listdir(LATEX):
            shutil.copy(os.path.join(LATEX, f), d)
        open(os.path.join(d, 'compat_avant.tex'), 'w', encoding='utf-8').write(compat_doc(True))
        open(os.path.join(d, 'compat_apres.tex'), 'w', encoding='utf-8').write(compat_doc(False))
        for mo in moteurs:
            rc, log = compile_(mo, d, 'test_iws_notations.tex')
            ok = len(re.findall(r'IWSCHECK OK', log))
            fail = re.findall(r'IWSCHECK FAIL [^\n]*', log)
            res = re.search(r'IWSCHECK RESULTAT ([^\n]*)', log)
            good = rc == 0 and not fail and res and res.group(1).startswith('0 ')
            print('%-9s test : code %d ; vérifications OK %d ; échecs %d ; %s' % (mo, rc, ok, len(fail), 'conforme' if good else 'NON CONFORME'))
            for x in fail:
                print('    ', x)
            bad += not good
            for nom in ('compat_avant.tex', 'compat_apres.tex'):
                rc, log = compile_(mo, d, nom)
                err = re.findall(r'^! [^\n]*', log, re.M)
                print('%-9s %s : code %d %s' % (mo, nom, rc, ' '.join(err[:2]) if err else 'conforme'))
                bad += rc != 0
    print('résultat : %s' % ('conforme' if not bad else '%d contrôle(s) non conforme(s)' % bad))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
