#!/usr/bin/env python3
"""G0.7, lot L5 — vérification numérique de ζ_inf (anomalie A-G02-16). Python standard, sans dépendance.

Objet
  Vérifier que les valeurs numériques du manuscrit restent exactes lorsque le seuil ζ_min(k), défini par un
  minimum, est remplacé par l'infimum ζ_inf(k) (décision de clôture de G0.5a, A-G02-16) :
    - livre II l. 816 et 822 : ζ = 0,3986 (k = α/β) et 0,3772 (k = (α + g)/β, g = 0,2) ;
    - annexe D, seuil de compétition, et livre II l. 861–866 : g_comp = 0,3757, solution de
      ζ_inf((α − g)/β) = ζ ;
  et contrôler, sur ces cas, les deux faits qui fondent la rédaction : l'infimum est atteint lorsqu'il est
  < 1, et pour k = 0 la borne 1 n'est pas atteinte.

Expressions (annexe D, section « Seuil de compétition »)
  Λ_q(x; k) = 1 + λ q k² tanh²x / (1 + q k² tanh²x)
  ψ(x; k)   = x / (Λ_q(x; k) tanh x),   x > 0          (prolongée par 1 en x = 0)
  ζ_inf(k)  = inf_{x > 0} ψ(x; k)
Paramètres de référence (annexe F l. 132) : ζ = 0,8 ; λ = 2 ; α = 0,45 ; β = 0,12 ; branche à deux
composantes actives : q = 2 (le cas q = 1 est affiché pour comparaison, il ne correspond pas au manuscrit).

Méthode numérique
  ζ_inf : grille logarithmique de 20 001 points sur [1e-6, 1e2], puis section dorée (200 itérations) sur
  l'intervalle encadrant le minimum de grille ; atteinte : le minimiseur trouvé est intérieur (x > 1e-3) et
  ψ(x*) < lim_{x→0} ψ = 1.
  g_comp : dichotomie (60 itérations) sur [0, α) de g ↦ ζ_inf((α − g)/β) − ζ.
Tolérances : les valeurs calculées doivent coïncider avec les valeurs publiées à l'arrondi affiché
  (|calcul − valeur| ≤ 5e-5) ; écarts au-delà : code de sortie 1.

Portée
  Vérification numérique de cas particuliers. Elle ne remplace pas les énoncés généraux, démontrés dans la
  formalisation Lean (iws-lean, IWS/AnnexD/CompetitionThreshold.lean : exists_amplitude_of_zetaInf_lt,
  not_exists_amplitude_of_lt_zetaInf, exists_psiComp_eq_zetaInf, exists_amplitude_iff,
  psiComp_zero_k_gt_one), que ce script ne réexécute pas.

Usage : python3 -I audits/G0/G0_07_controls/zeta_inf_check.py      (code 0 : conforme)
"""
import math
import sys

ZETA, LAM, ALPHA, BETA = 0.8, 2.0, 0.45, 0.12
TOL = 5e-5
ATTENDU = {'zeta_inf(alpha/beta), q=2': 0.3986, 'zeta_inf((alpha+0.2)/beta), q=2': 0.3772, 'g_comp, q=2': 0.3757}


def lam_q(x, k, q):
    t = math.tanh(x) ** 2
    return 1 + LAM * q * k * k * t / (1 + q * k * k * t)


def psi(x, k, q):
    return x / (lam_q(x, k, q) * math.tanh(x))


def zeta_inf(k, q):
    """Retourne (ζ_inf(k), minimiseur x*)."""
    xs = [10 ** (-6 + 8 * i / 20000) for i in range(20001)]
    i = min(range(len(xs)), key=lambda j: psi(xs[j], k, q))
    a, b = xs[max(i - 1, 0)], xs[min(i + 1, len(xs) - 1)]
    for _ in range(200):
        c, d = b - (b - a) * 0.618034, a + (b - a) * 0.618034
        if psi(c, k, q) < psi(d, k, q):
            b = d
        else:
            a = c
    x = (a + b) / 2
    return psi(x, k, q), x


def g_comp(q):
    f = lambda g: zeta_inf((ALPHA - g) / BETA, q)[0] - ZETA
    lo, hi = 0.0, ALPHA - 1e-9
    if f(lo) * f(hi) > 0:
        return None
    for _ in range(60):
        m = (lo + hi) / 2
        if f(lo) * f(m) <= 0:
            hi = m
        else:
            lo = m
    return (lo + hi) / 2


def main():
    res, err = {}, []
    for q in (2, 1):
        for g in (0.0, 0.2):
            k = (ALPHA + g) / BETA
            v, x = zeta_inf(k, q)
            atteint = x > 1e-3 and v < 1
            print('q=%d  k=%.6f  ζ_inf=%.6f  minimiseur x*=%.6f  atteint=%s' % (q, k, v, x, atteint))
            if q == 2:
                res['zeta_inf(%s/beta), q=2' % ('alpha' if g == 0 else '(alpha+0.2)')] = v
                if not atteint:
                    err.append('infimum non atteint pour q=2, g=%.1f' % g)
        gc = g_comp(q)
        print('q=%d  g_comp=%s' % (q, 'aucun changement de signe' if gc is None else '%.6f' % gc))
        if q == 2:
            res['g_comp, q=2'] = gc
    v0, x0 = zeta_inf(0.0, 2)
    print('k=0  inf ψ=%.9f atteint à la borne de grille x=%.1e ; ψ(1e-6)-1=%.2e ; ψ(0,5)=%.6f'
          % (v0, x0, psi(1e-6, 0.0, 2) - 1, psi(0.5, 0.0, 2)))
    if not (psi(1e-6, 0.0, 2) > 1 and psi(0.5, 0.0, 2) > 1 and x0 < 1e-3):
        err.append('k=0 : la borne 1 devrait être approchée en 0 sans être atteinte')
    for cle, val in ATTENDU.items():
        c = res.get(cle)
        ok = c is not None and abs(c - val) <= TOL
        print('%-34s calcul %.6f  publié %.4f  %s' % (cle, c if c is not None else float('nan'), val, 'OK' if ok else 'ÉCART'))
        if not ok:
            err.append('%s : %s, attendu %s' % (cle, c, val))
    print('résultat : %s' % ('conforme' if not err else '; '.join(err)))
    return 1 if err else 0


if __name__ == '__main__':
    sys.exit(main())
