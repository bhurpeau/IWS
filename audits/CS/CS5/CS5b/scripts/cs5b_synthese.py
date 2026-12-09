#!/usr/bin/env python3
"""CS5b — synthèse des quatre configurations, environnement et empreintes.

Lit les sorties de cs5b_run.py ; écrit sorties/configurations.{json,csv}, sorties/environnement.json et
SHA256SUMS (empreintes de tous les fichiers de audits/CS/CS5/CS5b, hors SHA256SUMS lui-même).
Usage (depuis ce dossier) : <python3.13 avec numpy> -I cs5b_synthese.py
"""
import csv
import hashlib
import json
import os
import platform
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cs5b_lib as L  # noqa: E402

ICI = os.path.dirname(os.path.abspath(__file__))
RAC = os.path.abspath(os.path.join(ICI, '..'))
S = os.path.join(RAC, 'sorties')


def lire(n):
    return json.load(open(os.path.join(S, n), encoding='utf-8'))


def main():
    scan, conv, per = lire('scan_spectral.json'), lire('convergence.json'), lire('periode_comparaison.json')
    hist = lire('hist_reimplementation.json')
    lignes = []
    for P, c in L.CONFIGS.items():
        sv, sh = scan[P]['valid'], scan[P]['hist_proto']
        gv = sv['racines'][0]['g_racine'] if len(sv['racines']) == 1 else None
        gh = sh['racines'][0]['g_racine'] if len(sh['racines']) == 1 else None
        D = L.periodes(gv, c['w'])[0][0]
        cy = L.cycle(D, gv, c['w'])
        cs = {x['variante']: x['g_F'] for x in conv['c_seuils'] if x['config'] == P}
        wn = 'script' if c['w'] == L.W_SCRIPT else 'F'
        lignes.append({
            'config': P, 'r_V': c['r_V'], 'w': c['w'], 'g_K': L.g_K(c['w']),
            'nb_racines_grille_valid': len(sv['racines']), 'nb_racines_grille_hist_proto': len(sh['racines']),
            'g_F_valid': gv, 'g_F_hist_proto_encadre': gh,
            'g_F_dichotomie_historique_hist_proto': scan[P]['dichotomie_historique_hist_proto'],
            'g_F_dichotomie_historique_valid': scan[P]['dichotomie_historique_valid'],
            'multiplicateur_critique': sv['racines'][0]['signe_multiplicateur_critique'] if gv else None,
            'Delta_en_g_F': D, 'chi_minus_en_g_F': cy['chi_minus'], 'theta_bar_en_g_F': cy['theta_bar'],
            'g_F_qs_E': per['g_F_qs_analytique'][wn]['g_F_qs_E'],
            'ecart_rel_g_F_qs': (per['g_F_qs_analytique'][wn]['g_F_qs_E'] - gv) / gv,
            'g_F_hist_euler_dt0.002': cs.get('hist_euler_dt0.0020'), 'g_F_hist_euler_dt0.001': cs.get('hist_euler_dt0.0010'),
            'g_F_hist_euler_dt0.0005': cs.get('hist_euler_dt0.0005'), 'g_F_hist_rk4_dt0.002': cs.get('hist_rk4_dt0.0020'),
            'g_F_valid_euler_h0.002': cs.get('valid_euler_h0.002'), 'g_F_valid_rk4_N1000': cs.get('valid_rk4_N1000'),
            'g_F_valid_rk4_N16000': cs.get('valid_rk4_N16000'),
            'g_F_publie': 0.0763, 'ecart_valid_publie': gv - 0.0763})
    eff = {'effet_reset_P2_moins_P1': lignes[1]['g_F_valid'] - lignes[0]['g_F_valid'],
           'effet_reset_P4_moins_P3': lignes[3]['g_F_valid'] - lignes[2]['g_F_valid'],
           'effet_w_P3_moins_P1': lignes[2]['g_F_valid'] - lignes[0]['g_F_valid'],
           'effet_w_P4_moins_P2': lignes[3]['g_F_valid'] - lignes[1]['g_F_valid'],
           'interaction': (lignes[3]['g_F_valid'] - lignes[2]['g_F_valid']) - (lignes[1]['g_F_valid'] - lignes[0]['g_F_valid'])}
    P1 = lignes[0]
    meth = {'periode_simulee_vs_E (hist_rk4 − valid_rk4, P1)': P1['g_F_hist_rk4_dt0.002'] - P1['g_F_valid'],
            'integration_Euler_de_Phi (valid_euler − valid_rk4, P1)': P1['g_F_valid_euler_h0.002'] - P1['g_F_valid'],
            'protocole_historique_complet (hist_euler_dt0.002 − valid_rk4, P1)': P1['g_F_hist_euler_dt0.002'] - P1['g_F_valid'],
            'localisation (dichotomie historique − bissection encadrée, protocole historique, P1)':
                P1['g_F_dichotomie_historique_hist_proto'] - P1['g_F_hist_proto_encadre'],
            'reproduction_bit_a_bit_de_la_sortie_historique': hist['g_F']}
    out = {'configurations': lignes, 'effets_g_F_valid': eff, 'effets_methode': meth}
    json.dump(out, open(os.path.join(S, 'configurations.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    with open(os.path.join(S, 'configurations.csv'), 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(lignes[0]), quoting=csv.QUOTE_NONNUMERIC)
        w.writeheader()
        w.writerows(lignes)
    import numpy
    env = {'python': sys.version, 'executable': sys.executable, 'options': '-I (isolé)', 'numpy': numpy.__version__,
           'numpy_chemin': numpy.__file__, 'plateforme': platform.platform(), 'machine': platform.machine(),
           'reference': 'IWS_2@a39c2d2b6284964134fdb1052e4556ca6ae5eab3',
           'fii11_cycle.py_sha256': hashlib.sha256(open(os.path.join(RAC, 'historique', 'fii11_cycle.py'), 'rb').read()).hexdigest(),
           'IWS_2_HEAD': subprocess.run(['git', '-C', '/Users/lamquiem/Documents/Recherches/IWS_2', 'rev-parse', 'HEAD'],
                                        capture_output=True, text=True).stdout.strip(),
           'note': "numpy n'est utilisé que par le script historique et par ce script (version) ; cs5b_lib et "
                   "cs5b_run n'importent que la bibliothèque standard"}
    json.dump(env, open(os.path.join(S, 'environnement.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    sums = []
    for d, _, fs in sorted(os.walk(RAC)):
        if '__pycache__' in d:
            continue
        for f in sorted(fs):
            if f == 'SHA256SUMS':
                continue
            p = os.path.join(d, f)
            sums.append('%s  %s' % (hashlib.sha256(open(p, 'rb').read()).hexdigest(), os.path.relpath(p, RAC)))
    open(os.path.join(RAC, 'SHA256SUMS'), 'w', encoding='utf-8').write('\n'.join(sums) + '\n')
    print(json.dumps({'effets': eff, 'methode': meth}, indent=1, ensure_ascii=False))


if __name__ == '__main__':
    main()
