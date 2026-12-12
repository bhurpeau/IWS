#!/usr/bin/env python3
"""CS8-final (AR-03) - libellés accentués des trois figures françaises du Tome III.

Réemploie sans le modifier le code de tracé validé en CS7c (cs7c_figures_III.py) et les données archivées d'IWS_1
(lecture seule). Aucune simulation : seules changent les chaînes du dictionnaire FR. Contrôles :
 (a) le rendu avec le dictionnaire FR d'origine est comparé aux PNG historiques sur les quatre canaux (numpy ; et non
     par ImageChops.getbbox, qui sur une image RGBA n'examine que le canal alpha) ;
 (b) la taille est inchangée et tous les pixels modifiés sont dans les boîtes des libellés modifiés (cadre de légende
     compris). Quand le rejeu historique n'est pas exact (figure_raccord_frontiere : 213 pixels à un niveau près), le
     fichier final garde les pixels de l'original hors des boîtes.
Usage (racine du dépôt) : python3 -I cs8f_figures_fr.py IWS_1 REP_TEMPORAIRE   (matplotlib 3.10.9)
"""
import importlib.util
import os
import shutil
import sys

import numpy as np
from PIL import Image

spec = importlib.util.spec_from_file_location('c7', 'audits/CS/CS7/CS7c/figures/cs7c_figures_III.py')
c7 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c7)
from matplotlib.text import Text  # noqa: E402

ACCENTS = [('mnesique', 'mnésique'), ('inferieure', 'inférieure'), ('superieure', 'supérieure'), ('bornee', 'bornée'),
           ('reelles', 'réelles'), ('frontiere', 'frontière'), ('approprie"', 'approprié"'),
           ('region de reorganisation', 'région de réorganisation')]
HIST = dict(c7.FR)
NEUF = {}
for k, v in HIST.items():
    w = v
    for a, b in ACCENTS:
        w = w.replace(a, b)
    if w.endswith('= approprie'):
        w = w[:-1] + 'é'
    NEUF[k] = w
MOD = [k for k in HIST if HIST[k] != NEUF[k]]
NOMS = ['figure_separabilite_budgets.png', 'figure_frontiere_reponse.png', 'figure_raccord_frontiere.png']
src, tmp = sys.argv[1:3]
boites, marges, cadre = {}, [], {}
Fig = c7.plt.Figure
TL, SV = Fig.tight_layout, Fig.savefig
PAR = ('left', 'right', 'bottom', 'top', 'wspace', 'hspace')


def tl_capture(self, **kw):
    TL(self, **kw)
    marges.append({p: getattr(self.subplotpars, p) for p in PAR})


def rendre(dic, dst, tl=TL, sv=SV):
    c7.FR.clear()
    c7.FR.update(dic)
    Fig.tight_layout, Fig.savefig = tl, sv
    try:
        c7.main(src, dst, 'fr')
    finally:
        Fig.tight_layout, Fig.savefig = TL, SV


def mesure(chaines, fige):
    """Passe de mesure séparée des rendus conservés : cadre des figures et boîtes des chaînes modifiées."""
    def sv(self, out, **kw):
        n = os.path.basename(out)
        self.set_dpi(150)
        self.canvas.draw()
        r = self.canvas.get_renderer()
        if not fige:
            cadre[n] = self.get_tightbbox(r).padded(c7.plt.rcParams['savefig.pad_inches'])
        W, H = self.get_size_inches() * 150
        x, y, h = 0, 0, H
        if kw.get('bbox_inches') == 'tight':
            x, y, h = cadre[n].x0 * 150, cadre[n].y0 * 150, cadre[n].height * 150
        objets = [t for t in self.findobj(Text)]
        objets += [a.get_legend() for a in self.axes if a.get_legend()]  # le cadre de légende suit ses libellés
        for t in objets:
            txt = t.get_text() if isinstance(t, Text) else ' '.join(x.get_text() for x in t.get_texts())
            if any(c in txt for c in chaines):
                e = t.get_window_extent(r)
                boites.setdefault(n, []).append((e.x0 - x, h - (e.y1 - y), e.x1 - x, h - (e.y0 - y)))
    return sv


def lignes(dic):
    return [dic[k].split('\n')[i] for k in MOD for i, l in enumerate(HIST[k].split('\n'))
            if l != NEUF[k].split('\n')[i]]


print('chaînes modifiées :')
for k in MOD:
    print('  %s : %r -> %r' % (k, HIST[k], NEUF[k]))
rendre(HIST, tmp + '/hist')
rendre(HIST, tmp + '/mes', tl_capture, mesure(lignes(HIST), False))


def tl_fige():
    it = iter(marges)
    return lambda self, **kw: self.subplots_adjust(**next(it))


def sv_fige(self, out, **kw):
    if kw.get('bbox_inches') == 'tight':
        kw['bbox_inches'] = cadre[os.path.basename(out)]
    SV(self, out, **kw)


# mise en page (marges, cadre) figée sur celle du rendu historique : les accents ne déplacent pas le dessin
rendre(HIST, tmp + '/hist_fige', tl_fige(), sv_fige)
rendre(NEUF, tmp + '/neuf', tl_fige(), sv_fige)
rendre(NEUF, tmp + '/mes', tl_fige(), mesure(lignes(NEUF), True))
ok = True
os.makedirs('Volume_I/fig/scientifiques/fr', exist_ok=True)
L = lambda p: np.array(Image.open(p).convert('RGBA')).astype(int)  # noqa: E731
for n in NOMS:
    orig = 'Volume_I/fig/scientifiques/' + n
    o, h, g, v = L(orig), L(tmp + '/hist/' + n), L(tmp + '/hist_fige/' + n), L(tmp + '/neuf/' + n)
    ok &= o.shape == h.shape == g.shape == v.shape
    e = np.abs(o - h)
    print('%s : taille %s ; rendu historique rejoué : %d pixel(s) différent(s) de l\'original, écart maximal %d/255 ; '
          'marges figées = marges automatiques : %s' % (n, o.shape[:2], int((e > 0).any(axis=2).sum()), e.max(), not (h != g).any()))
    ok &= e.max() <= 1 and not (h != g).any()
    m = np.zeros(o.shape[:2], bool)
    for x0, y0, x1, y1 in boites[n]:
        m[max(0, int(y0) - 3):int(y1) + 4, max(0, int(x0) - 3):int(x1) + 4] = True
    # tout écart entre rendu historique et rendu accentué est dans les boîtes des libellés modifiés
    hors = int(((h != v).any(axis=2) & ~m).sum())
    ok &= hors == 0
    dst = 'Volume_I/fig/scientifiques/fr/' + n
    if e.max() == 0:
        shutil.copyfile(tmp + '/neuf/' + n, dst)
        mode = 'rendu accentué'
    else:  # original conservé partout ; seules les zones des libellés viennent du rendu accentué
        im = Image.open(orig)
        z = np.where(m[..., None], v, o).astype('uint8')
        Image.fromarray(z, 'RGBA').convert(im.mode).save(dst, dpi=im.info.get('dpi'))
        mode = 'original + zones de libellés du rendu accentué'
    f = L(dst)
    d = (f != o).any(axis=2)
    ok &= not (d & ~m).any()
    print('   écart dû aux accents hors des boîtes de libellés : %d ; fichier final (%s) : %d pixels modifiés, %d hors des boîtes'
          % (hors, mode, int(d.sum()), int((d & ~m).sum())))
print('BILAN :', 'conforme' if ok else 'NON CONFORME')
