#!/usr/bin/env python3
"""G0.9-e — sites finaux des correspondances manuscrit ↔ Lean (lecture seule ; tableau historique conservé).

notations/lean_crosswalk.csv décrit les correspondances à l'état IWS 23acd16 (commit_iws de la source). Ce script
recalcule, sans modifier ce tableau, où se trouvent leurs sites dans le manuscrit courant :
  - labels cités (prop:…, def:…, cor:…, sec:…, eq:…, annexe-…, t1-… entre parenthèses) : présence d'un \\label,
    \\resultstep ou \\resultheading{…}{label} identique dans le manuscrit courant (et à 23acd16) ;
  - plages de lignes citées (« livre II l. 434–490 », « annexe D l. 661–811 ») : report des lignes de 23acd16 vers
    l'état courant par les blocs du différentiel git ; une plage touchée par un bloc est signalée « modifiée ».
  - pour chaque plage reportée : plage prolongée jusqu'à la fin du paragraphe en cours (une phrase commencée dans la
    plage est couverte entièrement), et label stable de la section ou sous-section qui la contient (préféré aux
    numéros de ligne lorsqu'il existe).
Sortie : audits/G0/G0_09_controls/lean_sites_final.csv (dérivé distinct). --check compare au fichier présent.
Usage (racine IWS) : .venv-g0/bin/python -I audits/G0/G0_09_controls/lean_sites_check.py [--check]
"""
import argparse
import csv
import io
import re
import subprocess
import sys

import yaml

SRC = 'notations/lean_crosswalk_source.yaml'
OUT = 'audits/G0/G0_09_controls/lean_sites_final.csv'
FICHIERS = {'livre I': 'Volume_I/IWS_PART_I.tex', 'livre II': 'Volume_I/IWS_PART_II.tex',
            'livre III': 'Volume_I/IWS_PART_III.tex'}
LABEL = re.compile(r'(?<![\w-])((?:prop|def|cor|thm|lem|sec|eq|rem):[A-Za-z0-9-]+|annexe-[a-z0-9-]+|t[0-9]-[a-z0-9-]+)')
PLAGE = re.compile(r'(livre I{1,3}|annexe [A-L])\s+l\.\s*(\d+)(?:\s*[–-]\s*(\d+))?')


def git(*a):
    return subprocess.run(['git'] + list(a), capture_output=True, text=True, check=True).stdout


def fichier(doc):
    return FICHIERS.get(doc) or 'Volume_I/Annexes/IWS_ANNEXE_%s.tex' % doc.split()[-1]


def labels(ref):
    out = set()
    for f in git('ls-tree', '-r', '--name-only', ref, '--', 'Volume_I', 'Volume_II').split():
        if f.endswith('.tex'):
            txt = git('show', '%s:%s' % (ref, f))
            out |= set(re.findall(r'\\(?:label|resultstep)\{([^}]+)\}', txt))
            out |= set(re.findall(r'\\resultheading\{[^}]*\}\{([^}]+)\}', txt))
    return out


def blocs(base, f):
    out = []
    for m in re.finditer(r'^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@', git('diff', '-U0', base, 'HEAD', '--', f), re.M):
        a, b, c, d = int(m.group(1)), int(m.group(2) or 1), int(m.group(3)), int(m.group(4) or 1)
        out.append((a, b, c, d))
    return out


def reporter(l, bl):
    """Ligne courante correspondant à la ligne l de la base ; booléen « dans un bloc modifié »."""
    dec = 0
    for a, b, c, d in bl:
        if b == 0:            # insertion après la ligne a
            if a < l:
                dec += d
        elif a <= l <= a + b - 1:
            return c, True
        elif a + b - 1 < l:
            dec += d - b
    return l + dec, False


def paragraphe(lignes, fin):
    """Dernière ligne du paragraphe contenant la ligne fin (1-indexée) : jusqu'à la ligne vide suivante."""
    k = fin
    while k < len(lignes) and lignes[k].strip() and not lignes[k].lstrip().startswith('\\section'):
        k += 1
    return k


def section(lignes, debut, fin):
    """Label de la section ou sous-section contenant [debut, fin], avec ses bornes ; None si la plage déborde."""
    titres = [k + 1 for k, l in enumerate(lignes) if re.match(r'\s*\\(sub)?section\*?\{', l)]
    avant = [t for t in titres if t <= debut]
    if not avant:
        return None
    t = avant[-1]
    niveau = 'sub' if lignes[t - 1].lstrip().startswith('\\subsection') else ''
    suite = [u for u in titres if u > t and (niveau or not lignes[u - 1].lstrip().startswith('\\subsection'))]
    borne = (suite[0] - 1) if suite else len(lignes)
    m = re.search(r'\\label\{([^}]+)\}', '\n'.join(lignes[t - 1:t + 2]))
    if not m or fin > borne:
        return None
    return m.group(1), t, borne


def construire():
    src = yaml.safe_load(open(SRC, encoding='utf-8'))
    base = src['meta']['commit_iws']
    lab_base, lab_cour = labels(base), labels('HEAD')
    lignes = []
    for c in src['correspondances']:
        for lab in sorted(set(LABEL.findall(c['manuscrit']))):
            st = 'présent' if lab in lab_cour else ('absent (supprimé depuis %s)' % base[:7] if lab in lab_base else 'absent')
            lignes.append(dict(id=c['id'], reference=lab, fichier='', lignes_23acd16='', lignes_finales='',
                               lignes_paragraphe_complet='', label_section='', statut=st))
        for m in PLAGE.finditer(c['manuscrit']):
            f = fichier(m.group(1))
            d, fn = int(m.group(2)), int(m.group(3) or m.group(2))
            bl = blocs(base, f)
            (d2, md), (f2, mf) = reporter(d, bl), reporter(fn, bl)
            touche = md or mf or any(b and d <= a + b - 1 and a <= fn for a, b, c2, dd in bl) or \
                any(b == 0 and d <= a < fn for a, b, c2, dd in bl)
            if d2 == d and f2 == fn and not touche:
                st = 'inchangée'
            elif touche:
                st = 'modifiée dans la plage (texte réécrit ou inséré)'
            else:
                st = 'décalée'
            cour = open(f, encoding='utf-8').read().split('\n')
            fp = paragraphe(cour, f2)
            if fp > f2 and any(c2 <= fp and c2 + max(dd, 1) - 1 > f2 for a2, b2, c2, dd in bl if dd):
                st += ' ; suite du paragraphe modifiée (l. %d–%d)' % (f2 + 1, fp)
            sec = section(cour, d2, fp)
            lignes.append(dict(id=c['id'], reference=m.group(0), fichier=f, lignes_23acd16='%d–%d' % (d, fn),
                               lignes_finales='%d–%d' % (d2, f2), lignes_paragraphe_complet='%d–%d' % (d2, fp),
                               label_section=('%s (l. %d–%d)' % sec) if sec else '', statut=st))
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=['id', 'reference', 'fichier', 'lignes_23acd16', 'lignes_finales',
                                        'lignes_paragraphe_complet', 'label_section', 'statut'],
                       lineterminator='\n')
    w.writeheader()
    for l in lignes:
        w.writerow(l)
    return buf.getvalue(), lignes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    txt, lignes = construire()
    absents = [l for l in lignes if l['statut'].startswith('absent')]
    print('références : %d (labels %d, plages %d) ; labels absents : %d' % (
        len(lignes), sum(1 for l in lignes if not l['fichier']), sum(1 for l in lignes if l['fichier']), len(absents)))
    for l in lignes:
        if l['fichier'] or l['statut'] != 'présent':
            print('  %s %s : %s → %s ; paragraphe complet %s ; section %s (%s)' % (
                l['id'], l['reference'], l['lignes_23acd16'], l['lignes_finales'], l['lignes_paragraphe_complet'],
                l['label_section'] or '—', l['statut']))
    if a.check:
        ok = open(OUT, encoding='utf-8').read() == txt
        print('lean_sites_final.csv : %s' % ('à jour' if ok else 'ÉCART'))
        return 0 if ok and not absents else 1
    open(OUT, 'w', encoding='utf-8').write(txt)
    print('écrit %s' % OUT)
    return 0 if not absents else 1


if __name__ == '__main__':
    sys.exit(main())
