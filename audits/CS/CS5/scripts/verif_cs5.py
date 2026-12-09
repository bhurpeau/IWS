#!/usr/bin/env python3
"""CS5 — vérifications déterministes des résultats numériques du volume I (sans simulation).

Périmètre (consigne CS5, § 8) : vérification sur données existantes et recalcul déterministe à partir
des paramètres déclarés. Aucune intégration temporelle, aucun balayage de trajectoires, aucune
nouvelle expérimentation : seules des formules closes, des racines algébriques/transcendantes
scalaires d'équations d'équilibre et des valeurs propres de jacobiennes 3×3 sont évaluées. Les
valeurs qui exigent une intégration (période Δ(g), monodromie, g_F, g_F^qs, T*, θ̄ mesurée, g_ign,
g_app^{R2}, g_H^{R2}) ne sont pas recalculées : elles sont classées « non recalculées » dans
CS5_resultats_numeriques.csv.

Sources des paramètres : table « Paramètres de référence » de l'Annexe F (Volume_I/Annexes/
IWS_ANNEXE_F.tex) ; constantes du script archivé fii11_cycle.py (dépôt IWS_1, commit 8c82b96),
comparées à cette table, lecture seule.
Usage (racine du dépôt IWS) : python3 -I audits/CS/CS5/scripts/verif_cs5.py [IWS_1]
Bibliothèque standard seulement. Sortie : audits/CS/CS5/CS5_verifications.json. Code 0 si toutes
les vérifications déclarées « attendues conformes » le sont.
"""
import cmath
import json
import math
import os
import re
import sys

IWS1 = sys.argv[1] if len(sys.argv) > 1 else '../IWS_1'
OUT = 'audits/CS/CS5/CS5_verifications.json'
F = 'Volume_I/Annexes/IWS_ANNEXE_F.tex'

res = []


def check(ident, objet, site, valeur_manuscrit, calcul, tol, methode, attendu=True, note=''):
    ok = abs(calcul - valeur_manuscrit) <= tol
    res.append(dict(id=ident, objet=objet, site=site, manuscrit=valeur_manuscrit, recalcul=calcul,
                    tolerance=tol, conforme=ok, attendu_conforme=attendu, methode=methode, note=note))
    print('%-6s %-44s manuscrit %-12s recalcul %-14.6g %s' % (ident, objet[:44], valeur_manuscrit, calcul,
                                                             'OK' if ok else 'ÉCART'))


# ---------------------------------------------------------------- paramètres (Annexe F)
tex = open(F, encoding='utf-8').read()


def par(sym):
    m = re.search(r'^\$' + re.escape(sym) + r'\$ & \$([0-9]+(?:\{,\}[0-9]+)?)\$', tex, re.M)
    return float(m.group(1).replace('{,}', '.'))


P = {k: par(s) for k, s in [('zeta', r'\zeta'), ('lam', r'\lambda'), ('alpha', r'\alpha'), ('beta', r'\beta'),
                             ('g0', r'\gamma_0'), ('g1', r'\gamma_1'), ('k1', r'\kappa_1'), ('k2', r'\kappa_2'),
                             ('k3', r'\kappa_3'), ('Theta', r'\Theta'), ('rP', 'r_P'), ('rV', 'r_V')]}
for k, s in [('lchi', r'\lambda_\chi'), ('kQ', r'\kappa_Q'), ('rchi', r'r_\chi'), ('kchi', r'\kappa_\chi')]:
    P[k] = float(re.search(re.escape(s) + r'=([0-9]+(?:\{,\}[0-9]+)?)', tex).group(1).replace('{,}', '.'))
P['w'] = 0.98006
print('paramètres (Annexe F) :', P)

# ---------------------------------------------------------------- comparaison au script archivé
src = os.path.join(IWS1, 'fii11_cycle.py')
script = {}
if os.path.exists(src):
    s = open(src, encoding='utf-8').read()
    m = re.search(r'ALPHA, BETA, ZETA, G0, G1 = ([^\n]+)', s)
    script.update(zip(['alpha', 'beta', 'zeta', 'g0', 'g1'], map(float, m.group(1).split(','))))
    m = re.search(r'LCHI, KQ, RCHI, KCHI, K3, THK, RP = ([^\n]+)', s)
    script.update(zip(['lchi', 'kQ', 'rchi', 'kchi', 'k3', 'Theta', 'rP'], map(float, m.group(1).split(','))))
    script['w'] = math.tanh(float(re.search(r'np\.tanh\(([0-9.]+)\)', s).group(1)))
    script['k1'], script['k2'] = (float(x) for x in re.search(r'p \+ dt \* \(([0-9.]+) \* abs\(x\) \+ ([0-9.]+) \* abs\(v\)', s).groups())
    script['lam (m(n)=(1+n²)/(1+3n²))'] = 2.0
    relax_v = bool(re.search(r'v \*=|v = .*r_?V|RV', s))
    ecarts = {k: (P.get(k.split(' ')[0]), v) for k, v in script.items()
              if abs(P.get(k.split(' ')[0], v) - v) > 5e-6}
    res.append(dict(id='P-01', objet='paramètres Annexe F / fii11_cycle.py', site=F + ' ; IWS_1@8c82b96 fii11_cycle.py',
                    manuscrit='table F', recalcul='constantes du script', tolerance=5e-6,
                    conforme=set(ecarts) <= {'w'}, attendu_conforme=True,
                    methode='comparaison de valeurs',
                    note='écarts : %s ; seul w est attendu en écart (voir C-01)' % (ecarts or 'aucun')))
    print('P-01   paramètres F / script : écarts %s' % (ecarts or 'aucun'))
    res.append(dict(id='P-02', objet='relaxation de la vitesse au saut (r_V)', site='F (table : r_V = 0,5) ; fii11_cycle.py',
                    manuscrit=P['rV'], recalcul='aucune relaxation de v dans step_R2 ni dans floquet_rest (r_V = 1 de fait)'
                    if not relax_v else 'relaxation présente', tolerance=0, conforme=relax_v, attendu_conforme=False,
                    methode='lecture du code',
                    note='La monodromie de floquet_rest est M = Φ(Δ), sans R_V ; Annexe F écrit M = R_V Φ(Δ) avec r_V = 0,5.'))
    print('P-02   r_V dans le script archivé : %s' % ('présent' if relax_v else 'ABSENT (r_V = 1 de fait)'))
else:
    print('IWS_1 absent : P-01, P-02 non vérifiés')

# ---------------------------------------------------------------- formes closes
a, b, z, w = P['alpha'], P['beta'], P['zeta'], P['w']
check('C-01', 'w = tanh(2,2959) (constante du script)', 'F, paramètres', 0.98006, math.tanh(2.2959), 5e-6, 'forme close',
      attendu=False, note="Le script archivé fixe W = tanh(2,2959) = 0,979934 ; F déclare w = 0,98006 (= tanh(2,2979)). "
      "Écart de 1,3e-4 sur w, de provenance non documentée.")
tau_ign = math.sqrt((1 - z) / (3 * z - 1))
check('C-02', 'θ_ign = τ_ign/√2', 'E, F (HP-E-22)', 0.2673, tau_ign / math.sqrt(2), 5e-5, 'forme close',
      note='τ_ign = √((1−ζ)/(3ζ−1)) pour λ = 2')
gc = b * tau_ign / (math.sqrt(2) * w)
check('C-03', 'g_c = βτ_ign/(√2 w)', 'F § continuation ; livre II', 0.0327, gc, 5e-5, 'forme close')
check('C-04', 'pente c₁ = −w/α', 'livre II ; D ; F', -2.1779, -w / a, 5e-5, 'forme close')
gK = P['Theta'] * P['k3'] * P['lchi'] / (P['kchi'] * math.sqrt(2) * w)
check('C-05', 'g_K avec w = 0,98006 (F)', 'livre II ; E ; F', 0.03608, gK, 5e-6, 'forme close', attendu=False,
      note='0,0360747 s’arrondit à 0,03607 : la valeur publiée ne provient pas du w déclaré par F')
check('C-05b', 'g_K avec w = tanh(2,2959) (script)', 'livre II ; E ; F', 0.03608,
      P['Theta'] * P['k3'] * P['lchi'] / (P['kchi'] * math.sqrt(2) * math.tanh(2.2959)), 5e-6, 'forme close',
      note='la valeur publiée 0,03608 est celle du w du script archivé')
check('C-06', '1/β', 'F § Floquet', 8.3, 1 / b, 0.05, 'forme close')

# ---------------------------------------------------------------- arithmétique sur valeurs publiées
d2 = -2.1779 * gc + 0.3220 * gc ** 2
d3 = -2.1779 * 2 * gc + 0.3220 * (2 * gc) ** 2
check('A-01', 'développement à 2g_c', 'F § asymptotique', -0.0709, d2, 5e-5, 'arithmétique (c₁, c₂ publiés)')
check('A-02', 'développement à 3g_c', 'F § asymptotique', -0.1412, d3, 5e-5, 'arithmétique (c₁, c₂ publiés)')
check('A-03', '2π/ω_H avec ω_H = 0,334', 'F § continuation', 18.8, 2 * math.pi / 0.334, 0.05, 'arithmétique')
check('A-04', 'écart relatif (g_F^qs − g_F)/g_F (%), protocole P4', 'F § Floquet ; E ; livre II', 1.0,
      100 * (0.0760 - 0.0753) / 0.0753, 0.1, 'arithmétique (valeurs publiées arrondies)',
      note='A-CS-28/§ 6 (clôture CS5) : valeur non arrondie +0,95 %% (CS5b, sorties/p4_reference.json)')
check('A-04h', 'écart relatif historique (g_F − g_F^qs)/g_F (%), r_V = 1', 'F, note de provenance', 0.4,
      100 * (0.0763 - 0.0760) / 0.0763, 0.05, 'arithmétique', note='protocole historique seulement')
check('A-05', 'facteur g_H^{R2}/g_H ≥ (0,30/0,1285)', 'note FII11 ; livre II', 2.3, 0.30 / 0.1285, 0.05, 'arithmétique')
theta = [(0.1293, 0.1288), (0.2886, 0.2885), (0.3953, 0.3952), (0.7216, 0.7216)]
check('A-06', 'θ̄ : écart max sur les trois dernières', 'F § trace moyenne', 1e-4,
      max(abs(p - q) for p, q in theta[1:]), 1e-9, 'arithmétique')
tstar = [(31.6, 31.7), (24.8, 24.8), (17.8, 17.9), (14.9, 15.0), (12.2, 12.3)]
ecart = max(abs(p - q) / q for p, q in tstar) * 100
check('A-07', 'T* : écart relatif max des valeurs affichées (%)', 'F § durée minimale', 0.5, ecart, 0.0,
      'arithmétique', attendu=False,
      note="F : « inférieur à 0,5 %% ». Aux valeurs affichées (arrondies à 0,1), l'écart va de 0 à %.2f %% ; "
           "l'affirmation n'est pas vérifiable sans les valeurs non arrondies." % ecart)

# ---------------------------------------------------------------- R0 : branche résistante, Hopf (algébrique)


def m_of(r):
    return (1 + r * r) / (1 + (1 + P['lam']) * r * r)


def dm(r):
    L = 1 + P['lam']
    return (2 * r * (1 + L * r * r) - (1 + r * r) * 2 * L * r) / (1 + L * r * r) ** 2


def theta_eq(x, g):
    return (a * math.tanh(x) + g * w) / b


def Fres(x, g):
    return m_of(math.sqrt(2) * abs(theta_eq(x, g))) * x - z * math.tanh(x)


def x_res(g):
    """Racine négative de F_g par dichotomie sur (−2, −1e-9) ; unicité de la racine négative non supposée :
    la racine retenue est la plus proche de 0, repérée par un balayage du signe."""
    xs = [-1e-9 - k * 1e-3 for k in range(2000)]
    for x0, x1 in zip(xs, xs[1:]):
        if Fres(x0, g) * Fres(x1, g) <= 0:
            lo, hi = x1, x0
            for _ in range(200):
                mid = (lo + hi) / 2
                (lo, hi) = (mid, hi) if Fres(lo, g) * Fres(mid, g) > 0 else (lo, mid)
            return (lo + hi) / 2
    return None


def eig3(x, g):
    th = theta_eq(x, g)
    r = math.sqrt(2) * abs(th)
    s = 1.0 if th >= 0 else -1.0
    sech2 = 1 - math.tanh(x) ** 2
    J = [[0, 1, 0],
         [-m_of(r) + z * sech2, -(P['g0'] + P['g1'] * r), -dm(r) * math.sqrt(2) * s * x],
         [a * sech2, 0, -b]]
    tr = J[0][0] + J[1][1] + J[2][2]
    c2 = sum(J[i][i] * J[k][k] - J[i][k] * J[k][i] for i in range(3) for k in range(i + 1, 3))
    det = (J[0][0] * (J[1][1] * J[2][2] - J[1][2] * J[2][1]) - J[0][1] * (J[1][0] * J[2][2] - J[1][2] * J[2][0])
           + J[0][2] * (J[1][0] * J[2][1] - J[1][1] * J[2][0]))
    roots = [complex(0.4, 0.9) ** k for k in range(3)]       # Durand–Kerner sur λ³ − tr λ² + c2 λ − det
    for _ in range(500):
        new = []
        for i, ri in enumerate(roots):
            num = ri ** 3 - tr * ri ** 2 + c2 * ri - det
            den = 1
            for k, rk in enumerate(roots):
                if k != i:
                    den *= (ri - rk)
            new.append(ri - num / den)
        roots = new
    return roots


def maxre(g):
    x = x_res(g)
    return max(e.real for e in eig3(x, g)), x


for ident, gg, val in (('R-01', 0.120, -0.0025), ('R-02', 0.132, 0.0009)):
    mr, _ = maxre(gg)
    check(ident, 'max Re spec J à g = %.3f' % gg, 'F § continuation', val, mr, 5e-5, 'racine algébrique + valeurs propres')
lo, hi = 0.120, 0.132
for _ in range(60):
    mid = (lo + hi) / 2
    (lo, hi) = (mid, hi) if maxre(mid)[0] < 0 else (lo, mid)
gH = (lo + hi) / 2
check('R-03', 'g_H (max Re spec J = 0)', 'F ; livre II ; D', 0.1285, gH, 5e-5, 'racine algébrique + valeurs propres',
      attendu=False,
      note='racine fine 0,12856 (dichotomie sur [0,120 ; 0,132] ; un changement de signe est repéré, son unicité '
           'sur la branche n’est pas établie) ; max Re = %.1e en g = 0,1285, affiché « 0 » à 10⁻⁴ : la valeur publiée '
           'est le point du balayage où max Re s’annule à la précision affichée, non la racine arrondie' % maxre(0.1285)[0])
check('R-03b', 'max Re spec J à g = 0,1285 (affiché 0)', 'F § continuation', 0.0, maxre(0.1285)[0], 5e-5,
      'racine algébrique + valeurs propres')
omega = max(abs(e.imag) for e in eig3(x_res(gH), gH))
check('R-04', 'ω_H', 'F § continuation', 0.334, omega, 5e-4, 'valeurs propres en g_H recalculé')
check('R-05', 'x_res(0,145)', 'F § continuation', -0.2453, x_res(0.145), 5e-5, 'racine algébrique')
# c₁, c₂ par moindres carrés sur la racine algébrique : x(g_c+h) = c₁h + c₂h² + c₃h³ + c₄h⁴, h = 1e-3 … 12e-3
hs = [k * 1e-3 for k in range(1, 13)]
xs = [x_res(gc + hh) for hh in hs]
A = [[hh ** (i + 1) for i in range(4)] for hh in hs]
M = [[sum(A[r][i] * A[r][j] for r in range(len(hs))) for j in range(4)] + [sum(A[r][i] * xs[r] for r in range(len(hs)))]
     for i in range(4)]
for i in range(4):
    piv = max(range(i, 4), key=lambda r: abs(M[r][i]))
    M[i], M[piv] = M[piv], M[i]
    for r in range(4):
        if r != i:
            f = M[r][i] / M[i][i]
            M[r] = [u - f * v for u, v in zip(M[r], M[i])]
cfit = [M[i][4] / M[i][i] for i in range(4)]
check('R-06', 'c₁ (ajustement sur la racine)', 'livre II ; D ; F', -2.1779, cfit[0], 5e-5, 'racine algébrique + moindres carrés')
check('R-07', 'c₂ (ajustement sur la racine)', 'livre II ; D ; F', 0.3220, cfit[1], 5e-4, 'racine algébrique + moindres carrés',
      note='c₃ ≈ %.2f : une différence finie d’ordre 1 serait biaisée ; la forme close (A15) fait foi' % cfit[2])

check('R-08', 'racine numérique à 2g_c', 'F § asymptotique', -0.0710, x_res(2 * gc), 5e-5, 'racine algébrique')
check('R-09', 'racine numérique à 3g_c', 'F § asymptotique', -0.1421, x_res(3 * gc), 5e-5, 'racine algébrique')
rho, eta = 0.05, 1.0
check('C-07', 'g_c^{R1} = ρg_c/(ρ − ηwg_c)', 'E ; livre II (R1)', 0.0913, rho * gc / (rho - eta * w * gc), 5e-5,
      'forme close', note='ρ = 0,05, η = 1 (Annexe F) ; la valeur dynamique 0,0863 exige une intégration : non recalculée')

json.dump(dict(parametres=P, resultats=res), open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1,
          default=str)
bad = [r['id'] for r in res if r['conforme'] != r['attendu_conforme']]
print('vérifications : %d ; écarts inattendus : %s' % (len(res), bad or 'aucun'))
sys.exit(1 if bad else 0)
