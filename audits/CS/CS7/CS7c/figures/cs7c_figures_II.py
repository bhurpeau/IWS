#!/usr/bin/env python3
"""CS7c.3 — adaptation anglaise des deux figures scientifiques du Tome II (PDF matplotlib), sans recalcul.

Ni script ni données de ces figures ne sont archivés (CS5). Méthode : (1) dans le flux de contenu du PDF
original, seuls les blocs de texte français « q … cm BT … ET Q » sont retirés ; tous les autres opérateurs
(tracés, axes, graduations, valeurs, symboles mathématiques non traduits) restent octet pour octet ; le PDF est
réécrit avec une table xref recalculée ; (2) les libellés anglais sont composés par-dessus, en DejaVu Sans
(police des originaux), même corps, même ligne de base, même centrage ou même alignement que le français, dans
un document LaTeX autonome compilé par pdflatex (SOURCE_DATE_EPOCH fixé par l'appelant).
Contrôles : flux réduit = flux original privé exactement des blocs listés ; rasters original / réduit
différents seulement dans les boîtes d'encre des textes retirés.
Usage : python3 -I cs7c_figures_II.py DOSSIER_ORIGINAUX SORTIE
"""
import os
import re
import subprocess
import sys
import zlib

# fichier → (blocs à retirer : sous-chaîne du texte du bloc, libellés anglais : (x, y, ancre, rotation, TeX))
FIGS = {
    'figure_trois_seuils.pdf': (
        ['(epos stable)', '(ésistance)', '(e possible)', '(otocole)', '(ésistante)', '(instable)'],
        [(61.83, 27.82, 'base', 0, 'stable rest'),
         (154.65, 27.82, 'base', 0, 'resistance'),
         (314.58, 27.82, 'base', 0, 'capture possible'),
         (314.60, 17.73, 'base', 0, 'depending on the protocol'),
         (472.17, 27.82, 'base', 0, 'resistant branch'),
         (472.14, 17.73, 'base', 0, 'unstable')], 9),
    'figure_duree_appropriation.pdf': (
        ['(i) Tj\n2.7783203125 0 Td\n(n) Tj\n6.337890625 0 Td\n(t) Tj', '(d) Tj\n6.34765625 0 Td\n(u) Tj',
         '(édiction linéarisée)', '(dyade complète)'],
        [(236.25, 10.20, 'base', 0, r'intensity \textsl{g}'),
         (17.20, 154.60, 'base', 90, r'critical duration \textsl{T}\textsuperscript{*}(\textsl{g})'),
         (318.52, 253.51, 'base west', 0, 'linearized prediction'),
         (318.52, 238.43, 'base west', 0, 'complete dyad')], 10),
}
BLOC = re.compile(rb'q\n[^\n]*cm\nBT\n.*?\nET\nQ\n', re.S)


def reduire(pdf, motifs):
    b = open(pdf, 'rb').read()
    m = re.search(rb'/Contents (\d+) 0 R', b)
    n = m.group(1)
    o = re.search(rb'\n' + n + rb' 0 obj\n<< /Length (\d+) 0 R /Filter /FlateDecode >>\nstream\n', b)
    lobj = o.group(1)
    deb = o.end()
    fin = b.index(b'\nendstream', deb)
    flux = zlib.decompress(b[deb:fin])
    retires = []
    for blk in BLOC.findall(flux):
        if any(mt.encode('latin1') in blk for mt in motifs):
            retires.append(blk)
    assert len(retires) == len(motifs), (pdf, len(retires))
    nouveau = flux
    for blk in retires:
        assert nouveau.count(blk) == 1
        nouveau = nouveau.replace(blk, b'')
    z = zlib.compress(nouveau, 9)
    b2 = b[:deb] + z + b[fin:]
    b2 = re.sub(rb'\n' + lobj + rb' 0 obj\n\d+\nendobj', b'\n' + lobj + b' 0 obj\n' + str(len(z)).encode()
                + b'\nendobj', b2, count=1)
    # nouvelle table xref
    corps = b2[:b2.rindex(b'xref\n')]
    offs = {int(k.group(1)): k.start() + 1 for k in re.finditer(rb'\n(\d+) 0 obj\n', corps)}
    taille = max(offs) + 1
    xref = [b'xref\n0 %d\n0000000000 65535 f \n' % taille]
    for i in range(1, taille):
        xref.append(b'%010d 00000 n \n' % offs[i] if i in offs else b'0000000000 65535 f \n')
    trailer = b2[b2.index(b'trailer'):b2.index(b'startxref')]
    return (corps + b''.join(xref) + trailer + b'startxref\n%d\n%%%%EOF\n' % len(corps),
            flux, nouveau, retires)


TEX = r"""\documentclass[border=0pt]{standalone}
\usepackage[T1]{fontenc}
\usepackage[scaled=1]{DejaVuSans}
\usepackage{graphicx,tikz}
\pdfinfoomitdate=1 \pdftrailerid{} \pdfsuppressptexinfo=-1
\begin{document}
\begin{tikzpicture}[x=1bp,y=1bp,line width=0pt]
\node[anchor=south west,inner sep=0] at (0,0) {\includegraphics{%(red)s}};
\useasboundingbox (0,0) rectangle (%(w)s,%(h)s);
\fontsize{%(corps)s}{%(corps)s}\sffamily
%(noeuds)s
\end{tikzpicture}
\end{document}
"""


def main(src, dst):
    os.makedirs(dst, exist_ok=True)
    for f, (motifs, libelles, corps) in FIGS.items():
        pdf, avant, apres, retires = reduire(os.path.join(src, f), motifs)
        red = f.replace('.pdf', '_sans_texte_fr.pdf')
        open(os.path.join(dst, red), 'wb').write(pdf)
        with open(os.path.join(dst, f.replace('.pdf', '_blocs_retires.txt')), 'w', encoding='utf-8') as fh:
            for blk in retires:
                fh.write(blk.decode('latin1') + '\n')
        w, h = re.search(rb'/MediaBox \[ 0 0 ([\d.]+) ([\d.]+) \]', pdf).groups()
        noeuds = '\n'.join(r'\node[anchor=%s,inner sep=0,rotate=%d] at (%.2f,%.2f) {%s};' % (a, r, x, y, t)
                           for x, y, a, r, t in libelles)
        tex = f.replace('.pdf', '_en.tex')
        with open(os.path.join(dst, tex), 'w', encoding='utf-8') as fh:
            fh.write(TEX % {'w': w.decode(), 'h': h.decode(), 'red': red, 'corps': corps, 'noeuds': noeuds})
        subprocess.run(['pdflatex', '-interaction=nonstopmode', tex], cwd=dst, check=True,
                       stdout=subprocess.DEVNULL)
        os.replace(os.path.join(dst, tex.replace('.tex', '.pdf')), os.path.join(dst, f))
        for ext in ('.aux', '.log'):
            p = os.path.join(dst, tex.replace('.tex', ext))
            if os.path.exists(p):
                os.remove(p)
        print(f, ': blocs retirés', len(retires), '; flux', len(avant), '->', len(apres))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
