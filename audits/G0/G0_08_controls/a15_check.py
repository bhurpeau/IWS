#!/usr/bin/env python3
"""G0.8 — contrôle du lot scientifique A15 (A-G02-15, option A15-2), lecture seule, Python standard.

1. Calculs numériques rejoués (fonctions du recalcul D2, audits/G0/G0_03_crosswalk/D2_resistant_branch_check.py) et
   comparés aux valeurs écrites dans l'annexe D (arrondis du manuscrit).
2. Identités exactes en arithmétique rationnelle (fractions.Fraction), sur un échantillon déterministe de points :
   - regroupement des termes en m₂ : (m₂A²/2)c₁² + m₂ABc₁ + m₂B²/2 = (m₂/2)(Ac₁ + B)² (identité polynomiale) ;
   - sous Ac₁ + B = 0 : numérateur = ζc₁²/3 (énoncé de quad_cancel) ;
   - c₂ = −N/(m₁A) = −ζc₁²/(3m₁A) (énoncé de c2_eq_closed, avec c₁ = −w/α, A = √2α/β, B = √2w/β, en posant
     s = √2/β rationnel : l'identité ne dépend pas de l'irrationalité de √2).
3. Correspondance avec Lean : énoncés de quad_cancel, c2, c2_eq_closed, c2_pos lus au commit gelé de iws-lean
   (git show, jamais l'arbre de travail) ; hypothèses comparées à celles que le manuscrit utilise.
4. Domaine : paramètres de référence dans le domaine de xRes (0 ≤ λ, 1 < ζ(1+λ), ζ < 1, α, β, w > 0) et dans celui
   de c2_pos (ζ > 0, w ≠ 0, α > 0, m₁A < 0).
5. Texte : expressions LaTeX attendues présentes dans les passages corrigés.

Usage (racine IWS) : .venv-g0/bin/python -I audits/G0/G0_08_controls/a15_check.py   (code 0 si tout est conforme)
"""
import importlib.util
import os
import random
import subprocess
import sys
from fractions import Fraction as F

RACINE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
LEAN = os.path.join(os.path.dirname(RACINE), 'iws-lean')
COMMIT_LEAN = 'e9fb1a6728e458ab14aee37560633c27c5dbea03'
ANNEXE_D = os.path.join(RACINE, 'Volume_I/Annexes/IWS_ANNEXE_D.tex')
ANNEXE_F = os.path.join(RACINE, 'Volume_I/Annexes/IWS_ANNEXE_F.tex')
LIVRE_II = os.path.join(RACINE, 'Volume_I/IWS_PART_II.tex')

echecs = []


def verifier(nom, ok, detail=''):
    print('%-62s %s %s' % (nom, 'OK ' if ok else 'ÉCHEC', detail))
    if not ok:
        echecs.append(nom)


def d2():
    spec = importlib.util.spec_from_file_location(
        'd2', os.path.join(RACINE, 'audits/G0/G0_03_crosswalk/D2_resistant_branch_check.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def fr(x, n):
    """Arrondi à n décimales au format du manuscrit (virgule LaTeX)."""
    return ('%.*f' % (n, x)).replace('.', '{,}')


def numerique():
    m = d2()
    c = m.coeffs()
    xx, xg, gg = c['contrib']
    m2xx = c['m2'] * c['A'] ** 2 / 2 * c['c1'] ** 2
    reste = m.ZETA * c['c1'] ** 2 / 3
    print('a_xx c1^2 = %.6f (part m2 %.6f + reste ζc1²/3 %.6f)' % (xx, m2xx, reste))
    print('a_xg c1   = %.6f (entièrement en m2)' % xg)
    print('a_gg      = %.6f (entièrement en m2)' % gg)
    print('parts m2  : %.6f + %.6f + %.6f = %.3e' % (m2xx, xg, gg, m2xx + xg + gg))
    print('m1 A = %.6f ; c2 = %.6f' % (c['a2'], c['c2_simpl']))
    verifier('27,41 = part m2 + reste', abs(xx - (m2xx + reste)) < 1e-12)
    verifier('somme des parts en m2 nulle (flottants)', abs(m2xx + xg + gg) < 1e-9)
    verifier('somme des trois contributions = ζc1²/3', abs(xx + xg + gg - reste) < 1e-9)
    verifier('c2 (formule complète) = c2 (forme close)', abs(c['c2_full'] - c['c2_simpl']) < 1e-12)
    texte = open(ANNEXE_D, encoding='utf-8').read()
    attendus = {
        'a_{xx}c_1^2\\simeq' + fr(xx, 2): xx, 'a_{xg}c_1\\simeq' + fr(xg, 2): xg, 'a_{gg}\\simeq' + fr(gg, 2): gg,
        fr(m2xx, 2) + '\\), \\(' + fr(xg, 2) + '\\) et \\(' + fr(gg, 2): None,
        '\\zeta c_1^2/3\\simeq' + fr(reste, 4): reste, 'm_1A\\simeq' + fr(c['a2'], 4): c['a2'],
        fr(c['c2_simpl'], 4): c['c2_simpl'],
    }
    for s in attendus:
        verifier('annexe D contient « %s »' % s, s in texte)
    return c, m


def exact():
    rnd = random.Random(20261201)
    n = 200
    ok1 = ok2 = ok3 = True
    for _ in range(n):
        m1, m2, zeta, alpha, w, s = (F(rnd.randint(-97, 97) or 1, rnd.randint(1, 31)) for _ in range(6))
        A, B, c1 = F(rnd.randint(-97, 97), rnd.randint(1, 31)), F(rnd.randint(-97, 97), rnd.randint(1, 31)), \
            F(rnd.randint(-97, 97), rnd.randint(1, 31))
        ok1 &= m2 * A ** 2 / 2 * c1 ** 2 + m2 * A * B * c1 + m2 * B ** 2 / 2 == m2 / 2 * (A * c1 + B) ** 2
        B0 = -A * c1                                    # hypothèse h : A c1 + B = 0
        N = (m2 * A ** 2 / 2 + zeta / 3) * c1 ** 2 + m2 * A * B0 * c1 + m2 * B0 ** 2 / 2
        ok2 &= N == zeta * c1 ** 2 / 3
        if alpha != 0 and m1 != 0:                      # c2_eq_closed : α > 0 (≠ 0 suffit ici), m1 A ≠ 0
            Aa, Bb, cc = s * alpha, s * w, -w / alpha   # A = sα, B = sw, c1 = −w/α (s = √2/β)
            if Aa != 0:
                Nn = (m2 * Aa ** 2 / 2 + zeta / 3) * cc ** 2 + m2 * Aa * Bb * cc + m2 * Bb ** 2 / 2
                ok3 &= -Nn / (m1 * Aa) == -(zeta * cc ** 2) / (3 * m1 * Aa)
    verifier('identité (m2/2)(Ac1+B)² (%d points rationnels)' % n, ok1)
    verifier('quad_cancel : N = ζc1²/3 sous Ac1+B = 0 (exact)', ok2)
    verifier('c2_eq_closed : −N/(m1A) = −ζc1²/(3m1A) (exact)', ok3)


def lean():
    src = subprocess.run(['git', '-C', LEAN, 'show', COMMIT_LEAN + ':IWS/AnnexD/QuadraticTerm.lean'],
                         capture_output=True, text=True, check=True).stdout
    attendus = [
        'theorem quad_cancel (m₂ A B ζ c₁ : ℝ) (h : A * c₁ + B = 0) :',
        '(m₂ * A ^ 2 / 2 + ζ / 3) * c₁ ^ 2 + m₂ * A * B * c₁ + m₂ * B ^ 2 / 2 = ζ * c₁ ^ 2 / 3',
        'noncomputable def c2 (lam α β ζ w : ℝ) : ℝ := -(ζ * (-w / α) ^ 2) / (3 * GxCrit lam α β ζ)',
        'theorem c2_eq_closed (hα : 0 < α) (hβ : 0 < β) (hGx : GxCrit lam α β ζ ≠ 0) :',
        'theorem c2_pos (hζ : 0 < ζ) (hw : w ≠ 0) (hα : 0 < α) (hGx : GxCrit lam α β ζ < 0) :',
    ]
    for a in attendus:
        verifier('Lean %s : %s…' % (COMMIT_LEAN[:7], a[:44]), a in src)
    verifier('Lean : aucun sorry dans QuadraticTerm.lean', 'sorry' not in src)


def domaine(c, m):
    z, l, a, b, w = m.ZETA, m.LAM, m.ALPHA, m.BETA, m.W
    verifier('domaine xRes : 0 ≤ λ, 1 < ζ(1+λ), ζ < 1, α, β, w > 0',
             0 <= l and 1 < z * (1 + l) and z < 1 and a > 0 and b > 0 and w > 0)
    verifier('domaine c2_eq_closed : α, β > 0, m1A ≠ 0', a > 0 and b > 0 and c['a2'] != 0)
    verifier('domaine c2_pos : ζ > 0, w ≠ 0, α > 0, m1A < 0 (c2 > 0)',
             z > 0 and w != 0 and a > 0 and c['a2'] < 0 and c['c2_simpl'] > 0)


def texte():
    d = open(ANNEXE_D, encoding='utf-8').read()
    f = open(ANNEXE_F, encoding='utf-8').read()
    l2 = open(LIVRE_II, encoding='utf-8').read()
    for s in ['Ac_1+B=0.', '\\frac12m_2\\,(Ac_1+B)^2', 'm_1A\\neq0', '-\\frac{\\zeta c_1^2}{3m_1A}',
              'ni sur le\njacobien', 'sa valeur dépend\ndes paramètres']:
        verifier('annexe D : « %s »' % s.replace('\n', ' '), s in d)
    for nom, t in (('annexe F', f), ('livre II', l2)):
        verifier('%s : renvoi annexe-resistance-second-ordre' % nom, 'section~\\ref{annexe-resistance-second-ordre}' in t)
        verifier('%s : « annulent exactement »' % nom, 'annulent exactement' in t)
    for s, t in (("s'annulent presque", d), ('compensation entre trois', d), ('27{,}40', d), ('-52{,}31', d),
                 ('quasi-annulation', l2), ('pas encore établie', l2), ('compensation de ses', f)):
        verifier('formulation historique absente : « %s »' % s, s not in t)
    for s in ['généralement petit', 'indépendant de \\(m_2\\)', 'indépendante de \\(m_2\\)']:
        verifier('aucune affirmation « %s »' % s, s not in d + f + l2)


def main():
    c, m = numerique()
    exact()
    lean()
    domaine(c, m)
    texte()
    print('résultat : %s' % ('conforme' if not echecs else 'NON CONFORME (%d)' % len(echecs)))
    return 0 if not echecs else 1


if __name__ == '__main__':
    sys.exit(main())
