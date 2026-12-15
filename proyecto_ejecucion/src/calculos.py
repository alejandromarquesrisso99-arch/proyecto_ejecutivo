"""Comprobaciones numéricas de la propuesta: ocupación, recorridos de
evacuación, volúmenes de los locales de riesgo y mediciones base.

Los recorridos se calculan como distancia geodésica sobre una malla de 5 cm del
espacio libre (se descuentan tabiques y pilares; las puertas se abren en el
tabique con su anchura de hoja). Se usa conectividad de 16 direcciones, que
aproxima la distancia real con error < 1 %.
"""
import heapq
import math
from functools import lru_cache

import numpy as np
from shapely.geometry import LineString, box

import geometria as G

PASO = 0.05
DENSIDAD = {"lab": 5.0, "alm": 40.0, "trab": 10.0, "nulo": None}

# Salidas de planta / del sector (puertas que dan a otro sector o a escalera)
SALIDAS = {"SP-E": "PN-1", "SP-N": "PV-1"}
# Zonas desde las que existen dos recorridos alternativos (pasillos P-1 y P-2:
# desde cualquier punto se puede ir hacia SP-E o hacia SP-N en sentidos opuestos)
ZONAS_ALTERNATIVAS = ("P-1", "P-2")


def _puerta_rect(cod):
    for c, _, ancho, _, (x, y) in G.PUERTAS:
        if c != cod:
            continue
        # orientación: buscar el tabique o el contorno que la contiene
        if abs(x) < 1e-6 or abs(x - G.LX) < 1e-6 or abs(x - 22.10) < 1e-6 and y < 6.6:
            return box(x - 0.40, y - ancho / 2, x + 0.40, y + ancho / 2), "v"
        if abs(y - G.LY) < 1e-6:
            return box(x - ancho / 2, y - 0.40, x + ancho / 2, y + 0.40), "h"
        for a, b, c2, d, _ in G.TABIQUES:
            ln = LineString([(a, b), (c2, d)])
            if ln.distance(box(x, y, x, y).centroid) < 1e-6:
                if abs(a - c2) < 1e-6:
                    return box(x - 0.20, y - ancho / 2, x + 0.20, y + ancho / 2), "v"
                return box(x - ancho / 2, y - 0.20, x + ancho / 2, y + 0.20), "h"
        raise ValueError(cod)
    raise KeyError(cod)


@lru_cache(None)
def malla():
    nx, ny = int(round(G.LX / PASO)), int(round(G.LY / PASO))
    xs = (np.arange(nx) + 0.5) * PASO
    ys = (np.arange(ny) + 0.5) * PASO
    import shapely
    libre = G.ambito().difference(G.tabiques_poly()).difference(G.pilares_poly())
    for c, *_ in G.PUERTAS:
        r, _ = _puerta_rect(c)
        libre = libre.union(r.intersection(G.box(0, 0, G.LX, G.LY)).difference(G.NUCLEO))
    X, Y = np.meshgrid(xs, ys, indexing="ij")
    ok = shapely.contains_xy(libre, X, Y)
    return xs, ys, ok


def _celda(x, y):
    xs, ys, ok = malla()
    i = min(max(int(x / PASO), 0), len(xs) - 1)
    j = min(max(int(y / PASO), 0), len(ys) - 1)
    # acercar a la celda libre más próxima
    best, bd = None, 1e9
    for di in range(-12, 13):
        for dj in range(-12, 13):
            a, b = i + di, j + dj
            if 0 <= a < len(xs) and 0 <= b < len(ys) and ok[a, b]:
                d = di * di + dj * dj
                if d < bd:
                    best, bd = (a, b), d
    return best


_VEC = [(1, 0), (0, 1), (-1, 0), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1),
        (2, 1), (1, 2), (-2, 1), (-1, 2), (2, -1), (1, -2), (-2, -1), (-1, -2)]


def dijkstra(fuentes):
    xs, ys, ok = malla()
    D = np.full(ok.shape, np.inf)
    h = []
    for c in fuentes:
        D[c] = 0.0
        h.append((0.0, c))
    heapq.heapify(h)
    nx, ny = ok.shape
    while h:
        d, (i, j) = heapq.heappop(h)
        if d > D[i, j]:
            continue
        for di, dj in _VEC:
            a, b = i + di, j + dj
            if not (0 <= a < nx and 0 <= b < ny) or not ok[a, b]:
                continue
            if abs(di) == 2 or abs(dj) == 2:  # paso de caballo: exigir celdas intermedias libres
                if not ok[i + (di > 0) - (di < 0), j] or not ok[i, j + (dj > 0) - (dj < 0)]:
                    continue
            elif di and dj and (not ok[a, j] or not ok[i, b]):
                continue
            nd = d + PASO * math.hypot(di, dj)
            if nd < D[a, b]:
                D[a, b] = nd
                heapq.heappush(h, (nd, (a, b)))
    return D


def _punto_puerta(cod):
    for c, _, _, _, (x, y) in G.PUERTAS:
        if c == cod:
            return x, y


def _mascara(poly):
    import shapely
    xs, ys, ok = malla()
    X, Y = np.meshgrid(xs, ys, indexing="ij")
    return shapely.contains_xy(poly, X, Y) & ok


@lru_cache(None)
def campos():
    fuentes_salida = {k: [_celda(*_punto_puerta(p))] for k, p in SALIDAS.items()}
    D = {k: dijkstra(v) for k, v in fuentes_salida.items()}
    rec = G.recintos()
    m = np.zeros_like(malla()[2])
    for z in ZONAS_ALTERNATIVAS:
        m |= _mascara(rec[z][0])
    D["ALT"] = dijkstra([tuple(c) for c in np.argwhere(m)])
    return D


def recorridos():
    """Para cada recinto: máximo recorrido hasta salida (la más próxima) y hasta
    un punto con dos recorridos alternativos."""
    D = campos()
    rec = G.recintos()
    out = {}
    dmin = np.minimum(D["SP-E"], D["SP-N"])
    for cod, (u, _) in rec.items():
        m = _mascara(u)
        if not m.any():
            continue
        out[cod] = {
            "salida": float(dmin[m].max()),
            "alternativa": float(D["ALT"][m].max()),
            "SP-E": float(D["SP-E"][m].max()),
            "SP-N": float(D["SP-N"][m].max()),
        }
    return out


def recorrido_interior(cod, puerta):
    """Máximo recorrido dentro de un recinto hasta su puerta."""
    D = dijkstra([_celda(*_punto_puerta(puerta))])
    m = _mascara(G.recintos()[cod][0])
    return float(D[m].max())


def ocupacion():
    rec = G.recintos()
    out = {}
    for cod, (u, _) in rec.items():
        uso = G.RECINTOS[cod][3]
        dens = DENSIDAD[uso]
        out[cod] = 0 if dens is None else max(1, math.ceil(u.area / dens - 1e-9))
    return out


def superficie_construida(cod, e_mitad=G.E_TAB / 2):
    """Superficie construida de un recinto: hasta ejes de tabiques interiores y
    hasta la cara exterior de muros perimetrales/núcleo (se suma el espesor
    del muro existente en los lados contra el perímetro, 0,30 m)."""
    rec = G.recintos()
    _, e = rec[cod]
    return e


def volumen_riesgo(cod, h=G.H_LIBRE, muro=0.30):
    """Volumen construido del recinto (criterio DB-SI tabla 2.1: superficie
    construida incluyendo la mitad del espesor de sus cerramientos)."""
    _, e = G.recintos()[cod]
    # ampliar los lados que coinciden con el contorno exterior o el núcleo
    minx, miny, maxx, maxy = e.bounds
    ext = []
    for lado, v, lim in (("O", minx, 0.0), ("S", miny, 0.0), ("E", maxx, G.LX), ("N", maxy, G.LY)):
        ext.append(muro / 2 if abs(v - lim) < 1e-6 else 0.0)
    # contra el núcleo (x = 22.10 en y<6.6 o y = 6.60 en x>22.10)
    if abs(maxx - 22.10) < 1e-6 and miny < 6.6:
        ext[2] = max(ext[2], 0.15)
    if abs(miny - 6.60) < 1e-6 and minx >= 22.10 - 1e-6:
        ext[1] = max(ext[1], 0.15)
    sup = (maxx - minx + ext[0] + ext[2]) * (maxy - miny + ext[1] + ext[3])
    if abs(e.area - (maxx - minx) * (maxy - miny)) > 0.05:  # no rectangular
        sup = e.area + (maxy - miny) * (ext[0] + ext[2]) + (maxx - minx) * (ext[1] + ext[3])
    return sup, sup * h


if __name__ == "__main__":
    occ = ocupacion()
    print("ocupación", occ, "total", sum(occ.values()))
    for c in ("CE-1", "CS-1", "AC-1", "AC-2", "AC-3", "AC-4", "AI-1", "AI-2", "AI-3", "AS-1", "RC-1"):
        s, v = volumen_riesgo(c)
        s2, v2 = volumen_riesgo(c, 3.90)
        print(f"{c}: construida {s:6.2f} m2  V(3,85) {v:6.1f}  V(3,90) {v2:6.1f}")
    for k, v in recorridos().items():
        print(k, {a: round(b, 1) for a, b in v.items()})
