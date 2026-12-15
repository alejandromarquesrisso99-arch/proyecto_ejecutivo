"""Esquema de tipus d'envà i de fals sostre (figura de la memòria; no substitueix els plànols)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as MPoly, Rectangle
from matplotlib.lines import Line2D
import geometria as G

FONS = {"FT-1": "#f4f1ea", "FT-2": "#d8ebf2", "FT-3": "#f6d9d4"}
TIPUS = {"T1": ("#4d4d4d", 2.2), "T2": ("#1b7896", 3.0), "T3": ("#c0392b", 3.6), "T4": ("#e67e22", 2.6)}


def dibuixa(ruta, mode="envans"):
    r = G.recintos()
    fig, ax = plt.subplots(figsize=(11.5, 8.2))
    ax.set_aspect("equal")
    ax.add_patch(Rectangle((-0.3, -0.3), G.LX + 0.6, G.LY + 0.6, fc="#a6a6a6", ec="none", zorder=0))
    for cod, (u, _) in r.items():
        nom, grup, pt, _, ft = G.RECINTOS[cod]
        fc = FONS[ft] if mode == "sostres" else "#ffffff"
        ax.add_patch(MPoly(list(u.exterior.coords), fc=fc, ec="none", zorder=1))
        ax.text(pt[0], pt[1] + 0.3, cod, ha="center", va="center", fontsize=9, weight="bold", zorder=5)
        sub = ft if mode == "sostres" else f"{u.area:.2f} m²"
        ax.text(pt[0], pt[1] - 0.3, sub, ha="center", va="center", fontsize=7, zorder=5, color="#333")
    ax.add_patch(MPoly(list(G.NUCLEO.exterior.coords), fc="#d0d0d0", ec="#555", lw=0.8, hatch="xx", zorder=1))
    ax.text(25.47, 3.3, "Escala protegida\ni ascensor\n(existent)", ha="center", va="center", fontsize=7.5)
    for a, b, c, d, t in G.TABIQUES:
        col, lw = TIPUS[t] if mode == "envans" else ("#555555", 1.6)
        ax.plot([a, c], [b, d], color=col, lw=lw, solid_capstyle="butt", zorder=3)
    h = G.PILAR / 2
    for x, y in G.PILARES:
        ax.add_patch(Rectangle((x - h, y - h), G.PILAR, G.PILAR, fc="#111", zorder=4))
    for cod, rec, yc, w, _ in G.HUECOS_PATIO:
        ax.plot([-0.15, -0.15], [yc - w / 2, yc + w / 2], color="#2e86c1", lw=6, zorder=4)
        ax.text(-0.75, yc, cod, rotation=90, ha="center", va="center", fontsize=7.5, color="#2e86c1")
    for cod, _, w, cls, (x, y), ori in G.PUERTAS:
        ax.plot(x, y, marker="o", ms=4, mfc="white", mec="#000", zorder=6)
        if mode == "envans" and cls not in ("EI2 30-C5", "existent"):
            ax.annotate(cls, (x, y), xytext=(4, 4), textcoords="offset points", fontsize=6, color="#c0392b", zorder=7)
    ax.text(-1.6, 12.0, "PATI INTERIOR", rotation=90, ha="center", va="center", fontsize=7.5, color="#555")
    ax.text(14.5, G.LY + 0.8, "APARCAMENT (altre sector)", ha="center", fontsize=7.5, color="#555")
    if mode == "envans":
        leg = [Line2D([0], [0], color=TIPUS[t][0], lw=TIPUS[t][1], label=f"{t} · {G.DESC_TIPUS[t]}") for t in TIPUS]
        leg.append(Line2D([0], [0], color="#2e86c1", lw=5, label="Buit nou al mur de bloc del pati"))
    else:
        txt = {"FT-1": "FT-1 · continu PGL 1 × BA 15 (general)", "FT-2": "FT-2 · continu PGL 1 × PPM 15 (H1), laboratori humit",
               "FT-3": "FT-3 · resistent al foc EI 120, magatzem d'etanol i vestíbul V1"}
        leg = [Rectangle((0, 0), 1, 1, fc=FONS[k], ec="#777", label=v) for k, v in txt.items()]
    ax.legend(handles=leg, loc="upper center", bbox_to_anchor=(0.5, -0.01), ncol=2, fontsize=7.2, frameon=False)
    ax.set_xlim(-2.4, G.LX + 0.8)
    ax.set_ylim(-0.8, G.LY + 1.5)
    ax.axis("off")
    fig.tight_layout()
    fig.savefig(ruta, dpi=200, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    dibuixa("../figuras/esquema_envans.png", "envans")
    dibuixa("../figuras/esquema_sostres.png", "sostres")
