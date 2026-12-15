"""Croquis de la propuesta (figura de la memoria, no sustituye a los planos)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as MPoly, Rectangle, Arc
import geometria as G

COL = {"INAGEA": "#d9ead3", "Biodiversidad": "#dde7f3", "Común": "#f3ead9",
       "Circulación": "#ffffff"}
TIPO = {"TA": ("#555555", 1.4), "TF": ("#b03a2e", 2.6), "TH": ("#1f6f8b", 2.0)}


def dibuja(ruta, recorridos=False):
    r = G.recintos()
    fig, ax = plt.subplots(figsize=(11.0, 7.9))
    ax.set_aspect("equal")
    # muros existentes
    ext = 0.30
    ax.add_patch(Rectangle((-ext, -ext), G.LX + 2 * ext, G.LY + 2 * ext, fc="#9a9a9a", ec="none", zorder=0))
    for cod, (u, e) in r.items():
        nombre, grupo, pt, _, _ = G.RECINTOS[cod]
        ax.add_patch(MPoly(list(u.exterior.coords), fc=COL[grupo], ec="none", zorder=1))
        ax.text(pt[0], pt[1] + 0.25, cod, ha="center", va="center", fontsize=8.5, weight="bold", zorder=5)
        ax.text(pt[0], pt[1] - 0.30, f"{u.area:.2f} m²", ha="center", va="center", fontsize=7, zorder=5,
                color="#333333")
    ax.add_patch(MPoly(list(G.NUCLEO.exterior.coords), fc="#cfcfcf", ec="#444444", lw=1.0, hatch="///", zorder=1))
    ax.text(25.45, 3.3, "NÚCLEO\nescalera y\nmontacargas\n(existente)", ha="center", va="center", fontsize=7.5)
    for a, b, c, d, t in G.TABIQUES:
        col, lw = TIPO[t]
        ax.plot([a, c], [b, d], color=col, lw=lw * 1.6, solid_capstyle="butt", zorder=3)
    h = G.PILAR / 2
    for x, y in G.PILARES:
        ax.add_patch(Rectangle((x - h, y - h), G.PILAR, G.PILAR, fc="#222222", zorder=4))
    # cegado y huecos al patio
    ax.plot([G.CEGADO[0], G.CEGADO[2]], [G.CEGADO[1], G.CEGADO[3]], color="#7a4b1e", lw=6, zorder=4)
    for cod, x, yc, w, _ in G.HUECOS_PATIO:
        ax.plot([-0.15, -0.15], [yc - w / 2, yc + w / 2], color="#2e86c1", lw=5, zorder=4)
        ax.text(-0.9, yc, cod, rotation=90, ha="center", va="center", fontsize=7, color="#2e86c1")
    # puertas (marca simple)
    for cod, _, w, cls, (x, y) in G.PUERTAS:
        ax.plot(x, y, marker="s", ms=4.5, mfc="white", mec="#000000", zorder=6)
    # accesos
    ax.annotate("Pasillo general\ndel edificio", xy=(0, 4.8), xytext=(-4.6, 4.8), fontsize=7.5, va="center",
                arrowprops=dict(arrowstyle="->", lw=0.8))
    ax.annotate("Aparcamiento", xy=(14.5, 19.2), xytext=(14.5, 21.1), fontsize=7.5, ha="center",
                arrowprops=dict(arrowstyle="->", lw=0.8))
    ax.text(-2.2, 12.8, "PATIO INTERIOR", rotation=90, ha="center", va="center", fontsize=7.5, color="#555")
    if recorridos:
        for pts in recorridos:
            xs, ys = zip(*pts)
            ax.plot(xs, ys, color="#27ae60", lw=1.3, ls="--", zorder=7)
    # leyenda
    from matplotlib.lines import Line2D
    leg = [Line2D([0], [0], color=TIPO[t][0], lw=TIPO[t][1] * 1.6, label=l) for t, l in
           (("TA", "TA · tabique general EI 60"), ("TF", "TF · tabique cortafuego EI 120"),
            ("TH", "TH · tabique de recinto húmedo EI 60"))]
    leg += [Line2D([0], [0], color="#7a4b1e", lw=5, label="Cegado de fábrica de ladrillo (EI 240)"),
            Line2D([0], [0], color="#2e86c1", lw=4, label="Hueco nuevo al patio"),
            Line2D([0], [0], marker="s", color="w", mec="k", ms=6, label="Puerta")]
    ax.legend(handles=leg, loc="upper center", bbox_to_anchor=(0.5, -0.02), ncol=3, fontsize=7.5, frameon=False)
    ax.set_xlim(-5.0, G.LX + 1.0)
    ax.set_ylim(-1.2, G.LY + 2.2)
    ax.axis("off")
    # norte de plano
    ax.annotate("", xy=(G.LX + 0.4, G.LY + 1.8), xytext=(G.LX + 0.4, G.LY + 0.6),
                arrowprops=dict(arrowstyle="-|>", lw=1.2))
    ax.text(G.LX + 0.4, G.LY + 2.05, "Np", ha="center", fontsize=7.5)
    fig.tight_layout()
    fig.savefig(ruta, dpi=200, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    dibuja("../figuras/croquis_distribucion.png")
