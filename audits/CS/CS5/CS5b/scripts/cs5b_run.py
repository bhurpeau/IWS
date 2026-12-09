#!/usr/bin/env python3
"""CS5b — exécution de la validation numérique ciblée des protocoles R2.

Sections (argument : liste de sections, défaut : toutes) :
  hist     réimplémentation des fonctions historiques confrontée à la sortie archivée de fii11 ;
  periode  comparaison des méthodes de calcul du cycle (simulation historique / équation de E) ;
  facto    comparaison factorielle P1–P4 : monodromie M = R_V Φ(Δ), contrôles analytiques ;
  scan     balayage déclaré de ρ(g), encadrements, bissection encadrée, nature du multiplicateur critique ;
  conv     convergence : pas de temps, Euler/RK4, effets séparés (période, intégration, reset, w, localisation).
Sorties : ../sorties/<section>.json (et .csv pour les tableaux). Aucun script historique n'est modifié.
Usage (depuis ce dossier) : <python3.13 avec numpy> -I cs5b_run.py [sections...]
"""
import csv
import json
import math
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cs5b_lib as L  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sorties')
HIST_JSON = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'historique', 'output_theory',
                         'fii11_report.json')
N_RK4 = 4000           # pas RK4 par période (protocole de validation) ; convergence contrôlée en « conv »
G_HI = 0.16            # borne supérieure de l'intervalle historique
PAS_G = 0.0005         # pas de la grille déclarée en g
TOL_G = 1e-10          # tolérance de la bissection encadrée


def dump(nom, obj, lignes=None, champs=None):
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, nom + '.json'), 'w', encoding='utf-8') as fh:
        json.dump(obj, fh, indent=1, ensure_ascii=False, default=str)
    if lignes:
        with open(os.path.join(OUT, nom + '.csv'), 'w', encoding='utf-8', newline='') as fh:
            wr = csv.DictWriter(fh, fieldnames=champs or list(lignes[0].keys()), quoting=csv.QUOTE_NONNUMERIC)
            wr.writeheader()
            wr.writerows(lignes)


def bissection_encadree(f, a, b, fa, fb, tol=TOL_G):
    """Bissection sur f = ρ − 1, appelée seulement si f(a) et f(b) sont de signes opposés (vérifié)."""
    assert (fa < 0) != (fb < 0)
    n = 0
    while b - a > tol:
        m = 0.5 * (a + b)
        fm = f(m)
        n += 1
        if (fm < 0) == (fa < 0):
            a, fa = m, fm
        else:
            b, fb = m, fm
    return 0.5 * (a + b), n


def rho_analytique(g, w, r_V, N=N_RK4, methode='rk4'):
    rac, _ = L.periodes(g, w)
    if len(rac) != 1:
        raise RuntimeError('g = %r : %d racines de la période' % (g, len(rac)))
    return L.monodromie_analytique(g, w, r_V, N=N, methode=methode, D=rac[0])[3]


# ------------------------------------------------------------------------------------------------ hist
def s_hist():
    arch = json.load(open(HIST_JSON, encoding='utf-8'))
    w = L.W_SCRIPT
    lignes = []
    for gs, c in arch['cycles'].items():
        D, cm, tb = L.rest_cycle_hist(float(gs), w)
        lignes.append({'g': float(gs), 'Delta_archive': c['Delta'], 'Delta_reimpl': D, 'chi_archive': c['chi_minus'],
                       'chi_reimpl': cm, 'thbar_archive': c['theta_bar'], 'thbar_reimpl': tb,
                       'ecart_max_rel': max(abs(D / c['Delta'] - 1), abs(cm / c['chi_minus'] - 1),
                                            abs(tb / c['theta_bar'] - 1))})
    gK = L.g_K(w)
    gF = L.dichotomie_hist(lambda g: L.floquet_hist(g, w)['rho'], gK * 1.02, G_HI, 16)
    lo, hi = gK * 1.02, G_HI
    for _ in range(18):
        mid = 0.5 * (lo + hi)
        if L.rest_cycle_hist(mid, w)[2] > L.TH_IGN:
            hi = mid
        else:
            lo = mid
    gqs = 0.5 * (lo + hi)
    res = {'cycles': lignes, 'g_K': {'archive': arch['g_K'], 'reimpl': gK},
           'g_F': {'archive': arch['g_F'], 'reimpl': gF, 'ecart': gF - arch['g_F']},
           'g_F_qs': {'archive': arch['g_F_qs'], 'reimpl': gqs, 'ecart': gqs - arch['g_F_qs']},
           'signe_aux_bornes_dichotomie_historique': {
               'g_lo': gK * 1.02, 'rho_lo': L.floquet_hist(gK * 1.02, w)['rho'],
               'g_hi': G_HI, 'rho_hi': L.floquet_hist(G_HI, w)['rho']}}
    dump('hist_reimplementation', res, lignes)
    return res


# ------------------------------------------------------------------------------------------------ periode
def s_periode():
    lignes, multi = [], []
    for w_nom, w in (('script', L.W_SCRIPT), ('F', L.W_F)):
        gK = L.g_K(w)
        for g in (0.05, 0.0763, 0.08, 0.10, 0.16, round(gK * 1.02, 8)):
            rac, info = L.periodes(g, w)
            if len(rac) != 1:
                multi.append({'w': w_nom, 'g': g, 'racines': rac})
            h = L.rest_cycle_hist(g, w)
            for k, D in enumerate(rac):
                cy = L.cycle(D, g, w)
                lignes.append({'w': w_nom, 'g': g, 'racine': k + 1, 'nb_racines': len(rac),
                               'Delta_borne_inf': info['borne_inf'], 'Delta_E': D,
                               'Delta_hist': h[0] if h else None, 'ecart_Delta': (h[0] - D) if h else None,
                               'chi_minus_E': cy['chi_minus'], 'chi_minus_hist': h[1] if h else None,
                               'theta_plus_E': cy['theta_plus'], 'theta_minus_E': cy['theta_minus'],
                               'thbar_E': cy['theta_bar'], 'thbar_hist': h[2] if h else None,
                               'ecart_thbar': (h[2] - cy['theta_bar']) if h else None,
                               'premier_passage_verifie': cy['premier_passage_ok'],
                               'quasi_racines_tangentes': len(info['quasi_racines_sans_changement_de_signe'])})
    # g_F^qs analytique (θ̄(g) = θ_ign sur le cycle de E), indépendant de r_V
    qs = {}
    for w_nom, w in (('script', L.W_SCRIPT), ('F', L.W_F)):
        f = lambda g: L.cycle(L.periodes(g, w)[0][0], g, w)['theta_bar'] - L.TH_IGN  # noqa: E731
        a, b = 0.06, 0.09
        g0, n = bissection_encadree(f, a, b, f(a), f(b), 1e-12)
        qs[w_nom] = {'g_F_qs_E': g0, 'iterations': n, 'encadrement': [a, b]}
    res = {'grille_Delta': L.GRILLE_DELTA, 'cycles': lignes, 'g_multi_racines': multi, 'g_F_qs_analytique': qs}
    dump('periode_comparaison', res, lignes)
    return res


# ------------------------------------------------------------------------------------------------ facto
def s_facto():
    """Contrôles de monodromie, pour chaque configuration, au point g = 0,0763 et aux quatre g historiques."""
    lignes = []
    for P, c in L.CONFIGS.items():
        for g in (0.05, 0.0763, 0.08, 0.10, 0.16):
            rac, _ = L.periodes(g, c['w'])
            for k, D in enumerate(rac):
                cy, Phi, M, d = L.monodromie_analytique(g, c['w'], c['r_V'], D=D)
                dh = L.floquet_hist(g, c['w'], c['r_V'])
                lignes.append({'config': P, 'r_V': c['r_V'], 'w': c['w'], 'g': g, 'racine': k + 1, 'Delta': D,
                               'Phi11': Phi[0], 'Phi12': Phi[1], 'Phi21': Phi[2], 'Phi22': Phi[3],
                               'trace': d['trace'], 'det': d['det'], 'det_exact': d['det_exact'],
                               'residu_det_abs': d['residu_det_abs'], 'residu_det_rel': d['residu_det_rel'],
                               'mu1': d['mu'][0], 'mu2': d['mu'][1], 'nature': d['nature'], 'rho': d['rho'],
                               'jury_stable': d['jury_stable'], 'jury_coherent': d['jury_coherent'],
                               'pre_saut_rho': d['pre_saut_rho'],
                               'ecart_rho_pre_post': d['pre_saut_rho'] - d['rho'],
                               'rho_protocole_historique': dh['rho'], 'det_protocole_historique': dh['det'],
                               'Delta_protocole_historique': dh['Delta_discret']})
    # relation exacte des déterminants à cycle et paramètres identiques : det(r_V=0,5) = 0,5 det(r_V=1)
    rel = []
    for (Pa, Pb) in (('P2', 'P1'), ('P4', 'P3')):
        for la in lignes:
            if la['config'] != Pa:
                continue
            lb = next(x for x in lignes if x['config'] == Pb and x['g'] == la['g'] and x['racine'] == la['racine'])
            rel.append({'paire': Pa + '/' + Pb, 'g': la['g'], 'rapport_det': la['det'] / lb['det'],
                        'residu': la['det'] / lb['det'] - 0.5})
    dump('facto_monodromie', {'N_RK4': N_RK4, 'lignes': lignes, 'relation_det': rel}, lignes)
    dump('facto_relation_det', rel, rel)
    return lignes


# ------------------------------------------------------------------------------------------------ scan
def s_scan():
    res, lignes = {}, []
    for P, c in L.CONFIGS.items():
        w, r_V = c['w'], c['r_V']
        lo = L.g_K(w) * 1.02
        n = int(math.floor((G_HI - lo) / PAS_G + 1e-9))
        grille = [lo + i * PAS_G for i in range(n + 1)] + ([G_HI] if lo + n * PAS_G < G_HI else [])
        pts = []
        for g in grille:
            rac, _ = L.periodes(g, w)
            d = L.monodromie_analytique(g, w, r_V, D=rac[0])[3] if len(rac) == 1 else None
            dh = L.floquet_hist(g, w, r_V)
            pts.append({'config': P, 'g': g, 'nb_racines_periode': len(rac), 'rho_valid': d['rho'] if d else None,
                        'mu_dom_valid': d['mu_dominant'] if d else None, 'nature_valid': d['nature'] if d else None,
                        'rho_hist_proto': dh['rho'], 'mu_dom_hist_proto': dh['mu_dominant']})
        lignes += pts
        # encadrements sur la grille (protocole de validation, puis protocole historique + R_V)
        out = {}
        for cle, fn in (('valid', lambda g: rho_analytique(g, w, r_V)['rho'] - 1),
                        ('hist_proto', lambda g: L.floquet_hist(g, w, r_V)['rho'] - 1)):
            key = 'rho_' + cle
            enc = [(pts[i]['g'], pts[i + 1]['g']) for i in range(len(pts) - 1)
                   if (pts[i][key] - 1 < 0) != (pts[i + 1][key] - 1 < 0)]
            racines = []
            for a, b in enc:
                fa, fb = fn(a), fn(b)
                g0, it = bissection_encadree(fn, a, b, fa, fb)
                dd = rho_analytique(g0, w, r_V) if cle == 'valid' else L.floquet_hist(g0, w, r_V)
                racines.append({'encadrement': [a, b], 'signes': [fa, fb], 'g_racine': g0, 'iterations': it,
                                'mu_critique': dd['mu_dominant'], 'nature': dd['nature'],
                                'signe_multiplicateur_critique': (1 if float(dd['mu_dominant']) > 0 else -1)
                                if dd['nature'] == 'réels' else 'complexe'})
            out[cle] = {'nb_encadrements_sur_grille': len(enc), 'racines': racines,
                        'signe_borne_inf': pts[0][key] - 1, 'signe_borne_sup': pts[-1][key] - 1}
        # méthode historique (dichotomie 16 pas, sans contrôle des bornes) sur le protocole historique + R_V
        out['dichotomie_historique_hist_proto'] = L.dichotomie_hist(
            lambda g: L.floquet_hist(g, w, r_V)['rho'], lo, G_HI, 16)
        out['dichotomie_historique_valid'] = L.dichotomie_hist(
            lambda g: rho_analytique(g, w, r_V)['rho'], lo, G_HI, 16)
        out['grille'] = {'debut': lo, 'fin': G_HI, 'pas': PAS_G, 'points': len(grille)}
        res[P] = out
    dump('scan_spectral', res)
    dump('scan_points', lignes, lignes)
    return res


# ------------------------------------------------------------------------------------------------ conv
def s_conv():
    res = {}
    # (a) erreur d'estimation de la période par la simulation historique, selon dt
    a = []
    for g in (0.0763, 0.08, 0.10):
        D = L.periodes(g, L.W_SCRIPT)[0][0]
        for dt in (0.002, 0.001, 0.0005):
            h = L.rest_cycle_hist(g, L.W_SCRIPT, dt=dt)
            a.append({'g': g, 'dt': dt, 'Delta_E': D, 'Delta_hist': h[0], 'ecart': h[0] - D,
                      'thbar_E': L.cycle(D, g, L.W_SCRIPT)['theta_bar'], 'thbar_hist': h[2]})
    res['a_periode'] = a
    # (b) erreur d'intégration de Φ(Δ) sur le cycle exact (g = 0,0763, w du script), Euler/RK4
    g, w = 0.0763, L.W_SCRIPT
    D = L.periodes(g, w)[0][0]
    thp = L.cycle(D, g, w)['theta_plus']
    ref = L.phi_exact_trace(D, thp, 64000, 'rk4')
    ref2 = L.phi_exact_trace(D, thp, 32000, 'rk4')
    b = []
    for meth in ('euler', 'rk4'):
        for h in (0.002, 0.001, 0.0005):
            N = max(1, round(D / h))
            Phi = L.phi_exact_trace(D, thp, N, meth)
            for r_V in (1.0, 0.5):
                d = L.diagnostic(L._mul(L.R_V(r_V), Phi))
                dref = L.diagnostic(L._mul(L.R_V(r_V), ref))
                b.append({'methode': meth, 'h': D / N, 'N': N, 'r_V': r_V, 'rho': d['rho'], 'rho_ref': dref['rho'],
                          'erreur_rho': d['rho'] - dref['rho'],
                          'erreur_Phi_max': max(abs(Phi[j] - ref[j]) for j in range(4))})
    res['b_integration'] = {'g': g, 'Delta': D, 'reference': 'RK4, N = 64000',
                            'ecart_ref_32000_64000': max(abs(ref[j] - ref2[j]) for j in range(4)), 'lignes': b}
    # (c) seuil g_F par méthode : protocole historique Euler à plusieurs dt ; RK4 sur la trace historique ;
    #     protocole de validation à plusieurs N ; chaque configuration ; localisation par bissection encadrée
    c = []
    for P, cf in L.CONFIGS.items():
        w, r_V = cf['w'], cf['r_V']
        variantes = [('hist_euler_dt%.4f' % dt, (lambda dt: lambda g: L.floquet_hist(g, w, r_V, dt=dt)['rho'] - 1)(dt))
                     for dt in (0.002, 0.001, 0.0005)]
        variantes.append(('hist_rk4_dt0.0020', lambda g: L.floquet_hist(g, w, r_V, dt=0.002, methode='rk4')['rho'] - 1))
        variantes += [('valid_rk4_N%d' % N, (lambda N: lambda g: rho_analytique(g, w, r_V, N=N)['rho'] - 1)(N))
                      for N in (1000, 4000, 16000)]
        variantes.append(('valid_euler_h0.002', lambda g: rho_analytique(
            g, w, r_V, N=max(1, round(L.periodes(g, w)[0][0] / 0.002)), methode='euler')['rho'] - 1))
        for nom, f in variantes:
            a_, b_ = 0.06, 0.12
            fa, fb = f(a_), f(b_)
            if (fa < 0) == (fb < 0):
                c.append({'config': P, 'variante': nom, 'g_F': None, 'note': 'pas de changement de signe sur [0,06 ; 0,12]',
                          'f_a': fa, 'f_b': fb})
                continue
            g0, it = bissection_encadree(f, a_, b_, fa, fb, 1e-9)
            c.append({'config': P, 'variante': nom, 'g_F': g0, 'iterations': it, 'f_a': fa, 'f_b': fb})
    res['c_seuils'] = c
    dump('convergence', res, c, ['config', 'variante', 'g_F', 'iterations', 'f_a', 'f_b', 'note'])
    return res


SECTIONS = {'hist': s_hist, 'periode': s_periode, 'facto': s_facto, 'scan': s_scan, 'conv': s_conv}

if __name__ == '__main__':
    for s in (sys.argv[1:] or list(SECTIONS)):
        t0 = time.time()
        SECTIONS[s]()
        print('%-8s terminé en %.1f s' % (s, time.time() - t0), flush=True)
