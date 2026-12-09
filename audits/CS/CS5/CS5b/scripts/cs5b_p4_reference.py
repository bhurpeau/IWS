"""CS5 (clôture, A-CS-28/30/31) — grandeurs de référence du protocole P4.

Exploitation déterministe de cs5b_lib, sans nouveau paramètre : r_V = 0,5, w = 0,98006,
cycle par l'équation analytique de E, monodromie M = R_V Φ(Δ) (RK4, N = 4000).
Relit sorties/configurations.json et sorties/scan_spectral.json (seuil P4 déjà localisé en CS5b)
et calcule, au seuil et au point quasi-statique :
  Δ, χ⁻, θ⁺, θ⁻, θ̄, θ_ign, βΔ, e^{βΔ}, signe de ζ − m(√2 θ) aux extrémités du cycle,
  écart relatif (g_F^qs − g_F)/g_F, biais de période du protocole simulé (dt = 0,002, 0,001, 0,0005).
Aucune exploration paramétrique.
"""
import json
import math
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import cs5b_lib as L  # noqa: E402

SORTIES = os.path.join(os.path.dirname(ICI), 'sorties')


def bloc_cycle(g, w):
    rac, info = L.periodes(g, w)
    assert len(rac) == 1, rac
    c = L.cycle(rac[0], g, w)
    D = c['Delta']
    c.update({
        'g': g, 'nb_racines_periode': len(rac), 'beta_Delta': L.BETA * D,
        'rapport_theta_plus_moins': math.exp(L.BETA * D), 'theta_ign': L.TH_IGN,
        'raideur_en_theta_plus': L.ZETA - L.m_of(L.SQ2 * c['theta_plus']),
        'raideur_en_theta_moins': L.ZETA - L.m_of(L.SQ2 * c['theta_minus']),
        'raideur_en_theta_bar': L.ZETA - L.m_of(L.SQ2 * c['theta_bar']),
        'theta_moins_lt_ign_lt_theta_plus': c['theta_minus'] < L.TH_IGN < c['theta_plus'],
    })
    return c


def main():
    conf = {c['config']: c for c in json.load(open(os.path.join(SORTIES, 'configurations.json')))['configurations']}
    scan = json.load(open(os.path.join(SORTIES, 'scan_spectral.json')))
    p4 = conf['P4']
    w, rV = L.CONFIGS['P4']['w'], L.CONFIGS['P4']['r_V']
    gF, gqs = p4['g_F_valid'], p4['g_F_qs_E']
    au_seuil = bloc_cycle(gF, w)
    au_qs = bloc_cycle(gqs, w)
    _, _, _, M = L.monodromie_analytique(gF, w, rV)
    res = {
        'protocole': {'nom': 'P4', 'r_V': rV, 'w': w, 'cycle': 'équation analytique de E',
                      'monodromie': 'M = R_V Φ(Δ), post-saut → post-saut, RK4 N=4000'},
        'g_K': p4['g_K'],
        'g_F': gF, 'g_F_arrondi_4': round(gF, 4), 'g_F_arrondi_5': round(gF, 5),
        'g_F_encadrement_grille': scan['P4']['valid']['racines'][0]['encadrement'],
        'g_F_signes_encadrement': scan['P4']['valid']['racines'][0]['signes'],
        'nb_encadrements_grille': scan['P4']['valid']['nb_encadrements_sur_grille'],
        'multiplicateur_critique': scan['P4']['valid']['racines'][0]['signe_multiplicateur_critique'],
        'g_F_autres_protocoles_P4': {k: p4[k] for k in p4 if k.startswith('g_F_hist') or k.startswith('g_F_valid_')
                                     or k == 'g_F_dichotomie_historique_valid'},
        'diagnostic_au_seuil': {k: M[k] for k in M if not isinstance(M[k], (list, dict))},
        'cycle_au_seuil': au_seuil,
        'g_F_qs': gqs, 'g_F_qs_arrondi_4': round(gqs, 4),
        'cycle_au_point_qs': au_qs,
        'ecart_relatif_qs': (gqs - gF) / gF,
        'ecart_relatif_qs_P1_historique_protocole': conf['P1']['ecart_rel_g_F_qs'],
        'marge_arrondi_4': gF - 0.07525,
    }
    with open(os.path.join(SORTIES, 'p4_reference.json'), 'w', encoding='utf-8') as fh:
        json.dump(res, fh, ensure_ascii=False, indent=1, default=str)
    for k in ('g_F', 'g_F_qs', 'ecart_relatif_qs', 'marge_arrondi_4'):
        print(k, res[k])
    for k in ('Delta', 'chi_minus', 'theta_plus', 'theta_minus', 'theta_bar', 'theta_ign', 'beta_Delta',
              'rapport_theta_plus_moins', 'raideur_en_theta_plus', 'raideur_en_theta_moins',
              'raideur_en_theta_bar', 'theta_moins_lt_ign_lt_theta_plus'):
        print(k, au_seuil[k], au_qs[k])
    print(res['diagnostic_au_seuil'])


if __name__ == '__main__':
    main()
