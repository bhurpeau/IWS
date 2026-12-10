#!/usr/bin/env python3
"""CS7c.3 — nouveau rendu des trois figures scientifiques du Tome III à partir des données archivées.

Aucune simulation : les données sont lues dans les rapports JSON versionnés du dépôt historique IWS_1
(output_theory/fiii3_report.json, fiii9_report.json, fiii10_report.json), en lecture seule, et les constantes
de tracé (S_STAR, S_LO, S_HI) sont celles des scripts historiques. Le code de tracé reproduit à l'identique
celui de fiii3_stabilite.py, fiii9_frontiere.py et fiii10_raccord.py (IWS_1, HEAD 4240233) ; seuls les
libellés sont paramétrés (dictionnaires FR et EN).
Contrôle de fidélité : le rendu FR doit être identique, pixel pour pixel, aux PNG du volume (empreintes G0).
Usage : python3 -I cs7c_figures_III.py IWS_1 SORTIE {fr,en}   (Python muni de matplotlib)
"""
import json
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.patches as mpatches  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402

FR = {
    'f3_label': "$\\mathfrak{{B}}_{k}$ ({n} cl.)",
    'f3_x': "contenu mnesique  s  (le long de $u_1$)",
    'f3_t': "F-III.3 -- partition de la droite des contenus par budget "
            "d'histoires (classes = intervalles ; traits = seuils $b_H$)",
    'f9_l1': "branche inferieure $s_c^-$",
    'f9_l2': "branche superieure $s_c^+$ (fibre bornee)",
    'f9_l3': "histoires reelles (F-III.6, $D\\geq 15$)",
    'f9_y': "frontiere en $s$",
    'f9_t': "F-III.9 -- trois sections de la frontiere d'appropriation $\\Sigma_P$ (sonde 80)",
    'f10_bord': "bord noir = approprie",
    'f10_a1': "plafond $s_c^+$ (pli C)",
    'f10_a2': "fermeture de bande\n(candidat fronce, C)",
    'f10_a3': "ligne morte (C)",
    'f10_a4': "raccords K\n(flanc droit)",
    'f10_t': "F-III.10 -- la region de reorganisation : calendrier n "
             "(couleur) et issue (bord)\nles nappes de $\\Sigma_P$ se "
             "raccordent-elles aux bords de cellules ?",
}
EN = {
    'f3_label': "$\\mathfrak{{B}}_{k}$ ({n} cl.)",
    'f3_x': "mnesic content  s  (along $u_1$)",
    'f3_t': "F-III.3 -- partition of the content line by history budget "
            "(classes = intervals; ticks = thresholds $b_H$)",
    'f9_l1': "lower branch $s_c^-$",
    'f9_l2': "upper branch $s_c^+$ (bounded fiber)",
    'f9_l3': "real histories (F-III.6, $D\\geq 15$)",
    'f9_y': "boundary in $s$",
    'f9_t': "F-III.9 -- three sections of the appropriation boundary $\\Sigma_P$ (probe 80)",
    'f10_bord': "black border = appropriated",
    'f10_a1': "ceiling $s_c^+$ (fold C)",
    'f10_a2': "band closure\n(cusp candidate, C)",
    'f10_a3': "dead line (C)",
    'f10_a4': "K junctions\n(right flank)",
    'f10_t': "F-III.10 -- the reorganization region: schedule n "
             "(color) and outcome (border)\ndo the sheets of $\\Sigma_P$ join "
             "the cell boundaries?",
}


def fiii3(d, L, out):
    S_LO, S_HI = 0.002, 0.0135
    sched = {int(k): v for k, v in d['Y3']['nouveaux_par_niveau'].items()}
    fig, ax = plt.subplots(figsize=(9, 3.6))
    colors = ["#4878a8", "#c44e52", "#55a868"]
    for row, k in enumerate((1, 2, 3)):
        cuts = sorted(t for kk in range(1, k + 1) for t in sched[kk])
        edges = [S_LO] + cuts + [S_HI]
        for i, (a, b) in enumerate(zip(edges, edges[1:])):
            ax.plot([a, b], [3 - row] * 2, lw=9, solid_capstyle="butt",
                    color=colors[i % 3], alpha=0.85)
        for t in cuts:
            ax.plot([t, t], [3 - row - 0.28, 3 - row + 0.28], color="k", lw=1)
        ax.text(S_LO - 0.0006, 3 - row, L['f3_label'].format(k=k, n=len(cuts) + 1),
                ha="right", va="center", fontsize=10)
    ax.set_yticks([])
    ax.set_xlim(S_LO - 0.0022, S_HI + 0.0002)
    ax.set_ylim(0.4, 3.6)
    ax.set_xlabel(L['f3_x'])
    ax.set_title(L['f3_t'])
    for sp in ("top", "right", "left"):
        ax.spines[sp].set_visible(False)
    fig.tight_layout()
    fig.savefig(out, dpi=150)
    plt.close(fig)


def fiii9(d, L, out):
    S_STAR = 0.01627
    sec_th, sec_ch, sec_p, W4 = d['W1'], d['W2']['chi'], d['W2']['p'], d['W4']
    fig, axs = plt.subplots(1, 3, figsize=(13.5, 4.0), sharey=True)
    ths = [e["theta"] for e in sec_th if e["bords"]]
    scs = [e["bords"][0] for e in sec_th if e["bords"]]
    axs[0].plot(ths, scs, "o-", color="#4878a8", ms=5, lw=1.2, label=L['f9_l1'])
    th2 = [e["theta"] for e in sec_th if len(e["bords"]) > 1]
    sc2 = [e["bords"][1] for e in sec_th if len(e["bords"]) > 1]
    axs[0].plot(th2, sc2, "^", color="#4878a8", ms=8, mfc="white", label=L['f9_l2'])
    axs[0].plot([r["theta"] for r in W4], [S_STAR - r["fac_mesuree"] for r in W4], "s",
                color="#c44e52", ms=5, alpha=0.8, label=L['f9_l3'])
    axs[0].set_xlabel("$\\theta$")
    axs[0].set_title("section $(\\theta, s)$,  $p=\\chi=0$")
    axs[0].legend(fontsize=8)
    chs = [e["chi"] for e in sec_ch if e["bords"]]
    sccs = [e["bords"][0] for e in sec_ch if e["bords"]]
    axs[1].plot(chs, sccs, "o-", color="#55a868", ms=5, lw=1.2)
    axs[1].set_xlabel("$\\chi$")
    axs[1].set_title("section $(\\chi, s)$,  $p=\\theta=0$")
    pvs = [e["p"] for e in sec_p if e["bords"]]
    spcs = [e["bords"][0] for e in sec_p if e["bords"]]
    axs[2].plot(pvs, spcs, "o-", color="#8172b2", ms=5, lw=1.2)
    axs[2].set_xlabel("$p$")
    axs[2].set_title("section $(p, s)$,  $\\chi=\\theta=0$")
    axs[0].set_ylabel(L['f9_y'])
    for a in axs:
        for sp in ("top", "right"):
            a.spines[sp].set_visible(False)
    fig.suptitle(L['f9_t'], y=1.02)
    fig.tight_layout()
    fig.savefig(out, dpi=150, bbox_inches="tight")
    plt.close(fig)


def fiii10(d, L, out):
    TH, SS = d['X1']['TH'], d['X1']['SS']
    NN, ISS = {}, {}
    for th in TH:
        k = str(th)
        for j, s in enumerate(SS):
            NN[(th, s)] = d['X1']['n'][k][j]
            ISS[(th, s)] = d['X1']['issue'][k][j] == 'A'
    fig, ax = plt.subplots(figsize=(9.5, 6.0))
    nvals = sorted({NN[k] for k in NN})
    cmap = plt.cm.viridis
    for (th, s), n in NN.items():
        col_ = cmap((nvals.index(n)) / max(1, len(nvals) - 1))
        ax.scatter(th, s, c=[col_], s=46, marker="s",
                   edgecolors="k" if ISS[(th, s)] else "none",
                   linewidths=1.1 if ISS[(th, s)] else 0.0)
    handles = [mpatches.Patch(color=cmap(i / max(1, len(nvals) - 1)), label=f"n = {n}")
               for i, n in enumerate(nvals)]
    handles.append(mpatches.Patch(facecolor="white", edgecolor="k", label=L['f10_bord']))
    ax.legend(handles=handles, fontsize=8, loc="upper right", ncol=2)
    for tr in d['X2']['toutes']:
        (ta, sa), (tb, sb) = tr["a"], tr["b"]
        col_t = "#d62728" if tr["type"] == "K" else "#222222"
        lw_t = 2.4 if tr["type"] == "K" else 1.0
        ax.plot([ta, tb], [sa, sb], "-", color=col_t, lw=lw_t, alpha=0.9, zorder=3)
    ax.plot([], [], "-", color="#d62728", lw=2.4, label="transition K")
    ax.plot([], [], "-", color="#222222", lw=1.0, label="transition C")
    ax.annotate(L['f10_a1'], (0.100, 0.0187), xytext=(0.062, 0.0205), fontsize=8,
                arrowprops=dict(arrowstyle="->", lw=0.8))
    ax.annotate(L['f10_a2'], (0.1025, 0.013), xytext=(0.118, 0.0165), fontsize=8,
                arrowprops=dict(arrowstyle="->", lw=0.8))
    ax.annotate(L['f10_a3'], (0.105, 0.004), xytext=(0.088, 0.0015), fontsize=8,
                arrowprops=dict(arrowstyle="->", lw=0.8))
    ax.annotate(L['f10_a4'], (0.122, 0.004), xytext=(0.135, 0.007), fontsize=8,
                arrowprops=dict(arrowstyle="->", lw=0.8))
    ax.set_xlabel("$\\theta$")
    ax.set_ylabel("$s$")
    ax.set_title(L['f10_t'])
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    fig.tight_layout()
    fig.savefig(out, dpi=150)
    plt.close(fig)


def main(src, dst, langue):
    L = FR if langue == 'fr' else EN
    j = lambda n: json.load(open(os.path.join(src, 'output_theory', n), encoding='utf-8'))  # noqa: E731
    os.makedirs(dst, exist_ok=True)
    fiii3(j('fiii3_report.json'), L, os.path.join(dst, 'figure_separabilite_budgets.png'))
    fiii9(j('fiii9_report.json'), L, os.path.join(dst, 'figure_frontiere_reponse.png'))
    fiii10(j('fiii10_report.json'), L, os.path.join(dst, 'figure_raccord_frontiere.png'))


if __name__ == '__main__':
    main(*sys.argv[1:4])
