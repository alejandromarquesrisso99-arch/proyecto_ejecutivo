"""Comprovacions numèriques: ocupació, volums de risc, recorreguts d'evacuació
i amidaments base dels capítols desenvolupats.

Els recorreguts es calculen com a distància geodèsica sobre una malla de 5 cm
de l'espai lliure (es descompten envans i pilars; les portes s'obren amb la
seva amplada), amb connectivitat de 16 direccions (error < 1 %).
"""
import heapq
import math
from functools import lru_cache

import numpy as np
import shapely
from shapely.geometry import LineString, box

import geometria as G

PAS = 0.05
DENSITAT = {"lab": 5.0, "alm": 40.0, "nul": None}
MUR_EXISTENT = 0.30          # gruix dels murs perimetrals existents (mitja part = 0,15)


# ---------------------------------------------------------------- ocupació
def ocupacio():
    out = {}
    for cod, (u, _) in G.recintos().items():
        d = DENSITAT[G.RECINTOS[cod][3]]
        out[cod] = 0 if d is None else max(1, math.ceil(u.area / d - 1e-9))
    return out


# ---------------------------------------------------------------- volums
def sup_construida(cod):
    """Superfície construïda del recinte: a eixos dels envans i fins a la meitat
    del mur existent en els costats que toquen el perímetre o el nucli."""
    _, e = G.recintos()[cod]
    extra = 0.0
    contorn = G.ambito().boundary
    for a, b in zip(e.exterior.coords[:-1], e.exterior.coords[1:]):
        seg = LineString([a, b])
        if seg.length > 1e-6 and contorn.buffer(1e-4).contains(seg):
            extra += seg.length * MUR_EXISTENT / 2
    return e.area + extra


def volum(cod, h=G.H_CALC):
    return sup_construida(cod) * h


# ---------------------------------------------------------------- evacuació
def _porta_rect(p):
    cod, _, ample, _, (x, y), ori = p
    a = max(ample, 0.80)
    if ori == "v":
        return box(x - 0.30, y - a / 2, x + 0.30, y + a / 2)
    return box(x - a / 2, y - 0.30, x + a / 2, y + 0.30)


@lru_cache(None)
def malla():
    nx, ny = int(round(G.LX / PAS)), int(round(G.LY / PAS))
    xs = (np.arange(nx) + 0.5) * PAS
    ys = (np.arange(ny) + 0.5) * PAS
    lliure = G.ambito().difference(G.tabiques_poly()).difference(G.pilares_poly())
    for p in G.PUERTAS:
        lliure = lliure.union(_porta_rect(p).intersection(G.ambito()))
    X, Y = np.meshgrid(xs, ys, indexing="ij")
    return xs, ys, shapely.contains_xy(lliure, X, Y)


def _cel(x, y):
    xs, ys, ok = malla()
    i0, j0 = int(min(max(x, 0), G.LX - 1e-6) / PAS), int(min(max(y, 0), G.LY - 1e-6) / PAS)
    best, bd = None, 1e9
    for di in range(-14, 15):
        for dj in range(-14, 15):
            a, b = i0 + di, j0 + dj
            if 0 <= a < len(xs) and 0 <= b < len(ys) and ok[a, b] and di * di + dj * dj < bd:
                best, bd = (a, b), di * di + dj * dj
    return best


_V = [(1, 0), (0, 1), (-1, 0), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1),
      (2, 1), (1, 2), (-2, 1), (-1, 2), (2, -1), (1, -2), (-2, -1), (-1, -2)]


def dijkstra(fonts):
    _, _, ok = malla()
    D = np.full(ok.shape, np.inf)
    h = [(0.0, c) for c in fonts]
    for c in fonts:
        D[c] = 0.0
    heapq.heapify(h)
    nx, ny = ok.shape
    sg = lambda v: (v > 0) - (v < 0)
    while h:
        d, (i, j) = heapq.heappop(h)
        if d > D[i, j]:
            continue
        for di, dj in _V:
            a, b = i + di, j + dj
            if not (0 <= a < nx and 0 <= b < ny) or not ok[a, b]:
                continue
            if (di and dj) and (not ok[i + sg(di), j] or not ok[i, j + sg(dj)] or not ok[a - sg(di), b] and abs(di) == 2):
                continue
            nd = d + PAS * math.hypot(di, dj)
            if nd < D[a, b]:
                D[a, b] = nd
                heapq.heappush(h, (nd, (a, b)))
    return D


def _porta(cod):
    return next(p for p in G.PUERTAS if p[0] == cod)


def _mascara(poly):
    xs, ys, ok = malla()
    X, Y = np.meshgrid(xs, ys, indexing="ij")
    return shapely.contains_xy(poly, X, Y) & ok


@lru_cache(None)
def camps():
    D = {}
    for nom, pcs in G.SALIDAS.items():
        D[nom] = dijkstra([_cel(*_porta(pc)[4]) for pc in pcs])
    # punts amb dos recorreguts alternatius: tot el distribuïdor D1 (des de
    # qualsevol punt s'arriba a dues sortides en sentits oposats)
    D["ALT"] = dijkstra([tuple(c) for c in np.argwhere(_mascara(G.recintos()["D1"][0]))])
    return D


def recorreguts(excloure=None):
    """Per recinte: recorregut màxim fins a la sortida més propera (amb una
    sortida inutilitzada si s'indica) i fins a un punt amb dues alternatives."""
    D = camps()
    noms = [n for n in G.SALIDAS if n != excloure]
    dmin = np.minimum.reduce([D[n] for n in noms])
    out = {}
    for cod, (u, _) in G.recintos().items():
        m = _mascara(u)
        out[cod] = {"sortida": float(dmin[m].max()), "alternatiu": float(D["ALT"][m].max())}
        for n in G.SALIDAS:
            out[cod][n] = float(D[n][m].max())
    return out


def recorregut_interior(cod, porta):
    x, y = _porta(porta)[4]
    D = dijkstra([_cel(x, y)])
    return float(D[_mascara(G.recintos()[cod][0])].max())


# ---------------------------------------------------------------- amidaments
def amidament_envans(h=G.H_CALC):
    """m2 per tipus: longitud a eixos (sense duplicar encontres) x altura fins
    al forjat. Criteri: no es dedueixen buits de porta <= 4 m2 (es compensen
    amb la formació de brancals, llindes i reforços)."""
    return {t: L * h for t, L in G.longitud_tabiques().items()}


def amidament_sostres():
    tot = {}
    for cod, (u, _) in G.recintos().items():
        ft = G.RECINTOS[cod][4]
        tot[ft] = tot.get(ft, 0) + u.area
    return tot


if __name__ == "__main__":
    oc = ocupacio()
    print("ocupació", oc, "total", sum(oc.values()))
    for c in G.RECINTOS:
        if G.RECINTOS[c][3] == "alm":
            s = sup_construida(c)
            print(f"{c}: Sc {s:6.2f}  V(3,40) {s*3.4:6.1f}  V(3,90) {s*3.9:6.1f}")
    r = recorreguts()
    for k, v in r.items():
        print(k, {a: round(b, 1) for a, b in v.items()})
    print("interior A1", round(recorregut_interior("A1", "P12"), 1), "A2", round(recorregut_interior("A2", "P17"), 1))
    print(amidament_envans(), amidament_sostres())
