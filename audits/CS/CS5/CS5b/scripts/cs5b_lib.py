"""CS5b — bibliothèque de validation numérique du repos périodique R2 (volume I, annexes E et F).

Objet strictement limité à la réconciliation des protocoles R2 (CS5b) :
  - cycle de l'interface par l'équation analytique de la période de E (annexe-r2-cycle-fixe) ;
  - profil exact de la trace sur ce cycle (annexe-r2-retour-trace, annexe-r2-moyenne-trace) ;
  - matrice fondamentale Φ(Δ) du système linéaire (annexe-r2-dynamique-lineaire), Euler ou RK4 ;
  - monodromie post-saut → post-saut M = R_V Φ(Δ), déterminant exact, critère de Schur–Jury ;
  - réimplémentation fidèle des fonctions historiques rest_cycle et floquet_rest de fii11_cycle.py
    (IWS_2@a39c2d2), paramétrées par dt, w et r_V (r_V = 1 et dt = 0,002 : protocole historique).
Bibliothèque standard seulement (numpy n'est utilisé que dans les contrôles croisés).
Aucun paramètre autre que w et r_V n'est modifié par rapport au script historique.
"""
import math

# ---------------------------------------------------------------- paramètres (fii11_cycle.py, table de F)
BETA, ZETA, G0, G1 = 0.12, 0.8, 0.25, 1.25
LCHI, KQ, RCHI, KCHI, K3, THK, RP = 0.2, 0.6, 0.8, 2.5, 0.5, 1.25, 0.35
W_SCRIPT = math.tanh(2.2959)          # fii11_cycle.py : W = float(np.tanh(2.2959))
W_F = 0.98006                         # table de F, livre II, D
TAU_IGN = math.sqrt((1 - ZETA) / (3 * ZETA - 1))
TH_IGN = TAU_IGN / math.sqrt(2)
C_CHI = KCHI * math.sqrt(2)
SQ2 = math.sqrt(2)

CONFIGS = {  # comparaison factorielle demandée (§ 5) : seuls r_V et w varient
    'P1': {'r_V': 1.0, 'w': W_SCRIPT},
    'P2': {'r_V': 0.5, 'w': W_SCRIPT},
    'P3': {'r_V': 1.0, 'w': W_F},
    'P4': {'r_V': 0.5, 'w': W_F},
}


def m_of(n):
    return (1 + n * n) / (1 + 3 * n * n)


def gamma(n):
    return G0 + G1 * n


def g_K(w):
    return THK * K3 * LCHI / (C_CHI * w)


# ---------------------------------------------------------------- cycle analytique (annexe E)
def chi_inf(g, w):
    return g * w / LCHI


def chi_minus(D, g, w):
    """χ⁻_*(Δ) = χ_∞ (1 − e^{−λΔ}) / (1 − (1 − r_χ) e^{−λΔ}) ; dénominateur > 0 pour Δ > 0."""
    E = math.exp(-LCHI * D)
    return chi_inf(g, w) * (1 - E) / (1 - (1 - RCHI) * E)


def pression(t, chi0, p0, g, w):
    """Solution explicite de E (annexe-r2-solution-pression), cas κ₃ ≠ λ_χ (ici 0,5 ≠ 0,2)."""
    ci = chi_inf(g, w)
    return (p0 * math.exp(-K3 * t) + C_CHI * ci / K3 * (1 - math.exp(-K3 * t))
            + C_CHI * (chi0 - ci) * (math.exp(-LCHI * t) - math.exp(-K3 * t)) / (K3 - LCHI))


def ecart_periode(D, g, w):
    """Écart de période de E : p(Δ ; χ⁺_*(Δ), r_P Θ) − Θ."""
    return pression(D, (1 - RCHI) * chi_minus(D, g, w), RP * THK, g, w) - THK


def _bissection(f, a, b, fa, tol=1e-15, nmax=200):
    for _ in range(nmax):
        m = 0.5 * (a + b)
        fm = f(m)
        if fm == 0 or (b - a) < tol * max(1.0, abs(m)):
            return m
        if (fa < 0) == (fm < 0):
            a, fa = m, fm
        else:
            b = m
    return 0.5 * (a + b)


GRILLE_DELTA = {'debut': 'borne inférieure de E : (1 − r_P)Θ/(c_χ χ_∞)', 'fin': 400.0, 'pas': 0.002}


def periodes(g, w, fin=GRILLE_DELTA['fin'], pas=GRILLE_DELTA['pas']):
    """Racines de l'écart de période sur la grille déclarée, puis bissection dans chaque encadrement.

    Renvoie (racines, info). Aucune unicité n'est supposée : toutes les racines encadrées sont gardées.
    info contient la borne inférieure, les extrema locaux de |écart| sans changement de signe
    (racines tangentes éventuelles, non encadrables) et les valeurs aux extrémités.
    """
    ci = chi_inf(g, w)
    if ci <= 0:
        return [], {'motif': 'χ_∞ ≤ 0'}
    lb = (1 - RP) * THK / (C_CHI * ci)
    f = lambda D: ecart_periode(D, g, w)  # noqa: E731
    racines, quasi = [], []
    a, fa = lb, f(lb)
    prev = (None, None)
    k = 1
    while True:
        b = lb + k * pas
        if b > fin:
            break
        fb = f(b)
        if fa == 0:
            racines.append(a)
        elif (fa < 0) != (fb < 0):
            racines.append(_bissection(f, a, b, fa))
        elif prev[0] is not None and abs(fa) < abs(prev[1]) and abs(fa) < abs(fb) and abs(fa) < 1e-6:
            quasi.append((a, fa))
        prev = (a, fa)
        a, fa = b, fb
        k += 1
    return racines, {'borne_inf': lb, 'ecart_borne_inf': f(lb), 'ecart_fin': f(fin) if fin > lb else None,
                     'quasi_racines_sans_changement_de_signe': quasi, 'fin': fin, 'pas': pas}


def cycle(D, g, w):
    """Grandeurs exactes du cycle de période D."""
    cm = chi_minus(D, g, w)
    thp = KQ * cm / (1 - math.exp(-BETA * D))
    return {'Delta': D, 'chi_minus': cm, 'chi_plus': (1 - RCHI) * cm, 'theta_plus': thp,
            'theta_minus': thp * math.exp(-BETA * D), 'theta_bar': KQ * cm / (BETA * D),
            'premier_passage_ok': premier_passage(D, g, w)}


def premier_passage(D, g, w, n=4000):
    """Contrôle : p < Θ sur [0, Δ) (E le démontre pour g ≥ 0 ; vérifié ici sur n points)."""
    c0 = (1 - RCHI) * chi_minus(D, g, w)
    return all(pression(D * i / n, c0, RP * THK, g, w) < THK for i in range(n))


# ---------------------------------------------------------------- matrice fondamentale
def _A(th):
    n = SQ2 * abs(th)
    return (0.0, 1.0, ZETA - m_of(n), -gamma(n))


def _mul(A, M):
    a, b, c, d = A
    m11, m12, m21, m22 = M
    return (a * m11 + b * m21, a * m12 + b * m22, c * m11 + d * m21, c * m12 + d * m22)


def phi_exact_trace(D, thp, N, methode='rk4'):
    """Φ(Δ) pour θ(t) = θ⁺ e^{−βt} exacte, N pas égaux, Euler ou RK4."""
    h = D / N
    M = (1.0, 0.0, 0.0, 1.0)
    th = lambda t: thp * math.exp(-BETA * t)  # noqa: E731
    for i in range(N):
        t = i * h
        if methode == 'euler':
            k = _mul(_A(th(t)), M)
            M = tuple(M[j] + h * k[j] for j in range(4))
        else:
            A1, A2, A4 = _A(th(t)), _A(th(t + h / 2)), _A(th(t + h))
            k1 = _mul(A1, M)
            k2 = _mul(A2, tuple(M[j] + h / 2 * k1[j] for j in range(4)))
            k3 = _mul(A2, tuple(M[j] + h / 2 * k2[j] for j in range(4)))
            k4 = _mul(A4, tuple(M[j] + h * k3[j] for j in range(4)))
            M = tuple(M[j] + h / 6 * (k1[j] + 2 * k2[j] + 2 * k3[j] + k4[j]) for j in range(4))
    return M


def R_V(r_V):
    return (1.0, 0.0, 0.0, r_V)


def diagnostic(M):
    """Trace, déterminant, multiplicateurs, rayon spectral, critère de Schur–Jury pour une 2×2."""
    tr = M[0] + M[3]
    det = M[0] * M[3] - M[1] * M[2]
    disc = tr * tr - 4 * det
    if disc >= 0:
        s = math.sqrt(disc)
        mu = [(tr + s) / 2, (tr - s) / 2]
        rho = max(abs(m) for m in mu)
        nature = 'réels'
        dom = max(mu, key=abs)
    else:
        rho = math.sqrt(det)
        mu = [complex(tr / 2, math.sqrt(-disc) / 2), complex(tr / 2, -math.sqrt(-disc) / 2)]
        nature = 'complexes conjugués'
        dom = mu[0]
    jury = abs(tr) < 1 + det and abs(det) < 1
    return {'trace': tr, 'det': det, 'mu': [str(m) if isinstance(m, complex) else m for m in mu],
            'nature': nature, 'mu_dominant': str(dom) if isinstance(dom, complex) else dom, 'rho': rho,
            'jury_stable': jury, 'jury_coherent': jury == (rho < 1)}


def det_exact(D, cm, r_V):
    """det 𝓜 = r_V exp(−γ₀Δ − √2 γ₁ κ_Q χ⁻/β) (proposition prop:E-determinant-monodromie)."""
    return r_V * math.exp(-G0 * D - SQ2 * G1 * KQ * cm / BETA)


def det_integral(D, thp, r_V):
    """Forme intégrale r_V exp(−∫Γ) avec ∫Γ = γ₀Δ + γ₁√2 θ⁺(1 − e^{−βΔ})/β : identique à det_exact sur un cycle."""
    return r_V * math.exp(-G0 * D - G1 * SQ2 * thp * (1 - math.exp(-BETA * D)) / BETA)


def monodromie_analytique(g, w, r_V, N=4000, methode='rk4', D=None):
    """Monodromie post→post sur le cycle analytique de période D (par défaut : unique racine, sinon erreur)."""
    if D is None:
        rac, _ = periodes(g, w)
        if len(rac) != 1:
            raise ValueError('nombre de racines de la période : %d (g = %r)' % (len(rac), g))
        D = rac[0]
    cy = cycle(D, g, w)
    Phi = phi_exact_trace(D, cy['theta_plus'], N, methode)
    M = _mul(R_V(r_V), Phi)
    dg = diagnostic(M)
    de = det_exact(D, cy['chi_minus'], r_V)
    dg.update({'det_exact': de, 'residu_det_abs': dg['det'] - de, 'residu_det_rel': (dg['det'] - de) / de})
    # convention pré-saut → pré-saut : Φ R_V, semblable à R_V Φ (même spectre si r_V > 0)
    Mpre = _mul(Phi, R_V(r_V))
    dp = diagnostic(Mpre)
    dg['pre_saut_trace'], dg['pre_saut_det'], dg['pre_saut_rho'] = dp['trace'], dp['det'], dp['rho']
    return cy, Phi, M, dg


# ---------------------------------------------------------------- réimplémentation des fonctions historiques
def rest_cycle_hist(g, w, warm=400.0, dt=0.002):
    """Copie fidèle de fii11_cycle.rest_cycle (np.mean → moyenne arithmétique ; mêmes opérations)."""
    chi, p, th = 0.0, 0.0, 0.0
    t, events, chi_m, ths = 0.0, [], [], []
    while t < warm:
        chi = chi + dt * (g * w - LCHI * chi)
        p = p + dt * (KCHI * SQ2 * abs(chi) - K3 * p)
        th = th + dt * (-BETA * th)
        if p > THK:
            events.append(t)
            chi_m.append(chi)
            th += KQ * chi
            chi *= (1 - RCHI)
            p *= RP
        if t > warm * 0.6:
            ths.append(th)
        t += dt
    if len(events) < 6:
        return None
    diffs = [b - a for a, b in zip(events[-8:][:-1], events[-8:][1:])]
    return sum(diffs) / len(diffs), sum(chi_m[-8:]) / len(chi_m[-8:]), sum(ths) / len(ths)


def floquet_hist(g, w, r_V=1.0, dt=0.002, methode='euler', n_conv=60, rendre_M=False):
    """Copie fidèle de fii11_cycle.floquet_rest pour r_V = 1 et methode = 'euler' ;
    r_V ≠ 1 : M ← R_V M au Kairos final (post→post) ; methode = 'rk4' : RK4 sur M avec θ(t) du
    schéma historique (état (χ, p, θ) toujours intégré par Euler au pas dt, comme dans le script)."""
    chi, p, th = 0.0, 0.0, 0.0
    evs = 0
    while evs < n_conv:
        chi = chi + dt * (g * w - LCHI * chi)
        p = p + dt * (KCHI * SQ2 * abs(chi) - K3 * p)
        th = th + dt * (-BETA * th)
        if p > THK:
            th += KQ * chi
            chi *= (1 - RCHI)
            p *= RP
            evs += 1
    M = (1.0, 0.0, 0.0, 1.0)
    fired, nstep = False, 0
    while not fired:
        if methode == 'euler':
            k = _mul(_A(th), M)
            M = tuple(M[j] + dt * k[j] for j in range(4))
        else:  # θ décroît exactement par e^{−βt} entre deux Kairos ; RK4 avec θ exact sur le pas
            A1, A2, A4 = _A(th), _A(th * math.exp(-BETA * dt / 2)), _A(th * math.exp(-BETA * dt))
            k1 = _mul(A1, M)
            k2 = _mul(A2, tuple(M[j] + dt / 2 * k1[j] for j in range(4)))
            k3 = _mul(A2, tuple(M[j] + dt / 2 * k2[j] for j in range(4)))
            k4 = _mul(A4, tuple(M[j] + dt * k3[j] for j in range(4)))
            M = tuple(M[j] + dt / 6 * (k1[j] + 2 * k2[j] + 2 * k3[j] + k4[j]) for j in range(4))
        chi = chi + dt * (g * w - LCHI * chi)
        p = p + dt * (KCHI * SQ2 * abs(chi) - K3 * p)
        th = th + dt * (-BETA * th)
        nstep += 1
        if p > THK:
            th += KQ * chi
            chi *= (1 - RCHI)
            p *= RP
            fired = True
    M = _mul(R_V(r_V), M)
    d = diagnostic(M)
    d['n_pas'] = nstep
    d['Delta_discret'] = nstep * dt
    if rendre_M:
        d['M'] = M
    return d


def dichotomie_hist(f_rho, lo, hi, n=16):
    """Méthode historique : dichotomie sans vérification du signe aux bornes (fii11_cycle.py)."""
    for _ in range(n):
        mid = 0.5 * (lo + hi)
        if f_rho(mid) > 1.0:
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi)
