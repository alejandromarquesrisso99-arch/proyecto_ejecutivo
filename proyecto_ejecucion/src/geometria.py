"""Model geomètric de l'estat reformat (base: Projecte Bàsic, plànols 03 i 04).

Coordenades en metres. Origen a la cara interior del mur oest (pati) i del mur
sud de l'àmbit; X cap a l'est del plànol, Y cap al nord (aparcament).
Les coordenades s'han extret del PDF vectorial del Projecte Bàsic (escala
1/100) i coincideixen amb les cotes del plànol 04.

Ajustos del Projecte d'Execució respecte del Bàsic (justificats a la memòria):
  * Paret A1|S9 desplaçada de y = 14,595 a y = 13,80, perquè el volum
    construït d'A1 quedi <= 200 m3 amb qualsevol altura lliure < 3,90 m.
  * Paret S4|S5 desplaçada de x = 9,15 a x = 9,45, perquè el volum de S5 no
    superi els 100 m3 amb altura 3,90 m.
"""
from shapely.geometry import box, LineString, Point
from shapely.ops import unary_union, polygonize

LX, LY = 28.85, 19.15
H_CALC = 3.90          # altura lliure sòl-forjat màxima considerada (guia: < 3,90 m)
H_FT = 2.70            # cota inferior del fals sostre (Projecte Bàsic)
PILAR = 0.35
NUCLEO = box(22.10, 0.00, LX, 6.60)   # escala protegida, ascensor i el seu mur nord

GRUIX = {"T1": 0.13, "T2": 0.13, "T3": 0.13, "T4": 0.11}
DESC_TIPUS = {
    "T1": "Envà general 15+15/70/15+15 BA amb llana mineral (EI 90)",
    "T2": "Envà de zona humida: 2 PPM 15 (H1) a la cara humida + 2 BA 15 (EI 90)",
    "T3": "Envà resistent al foc 2 PPF 15 / 70 / 2 PPF 15 amb llana mineral (EI 120)",
    "T4": "Trasdossat autoportant M70 + 2 PPF 15 sobre mur existent (A2)",
}

PILARES = [
    (5.85, 3.85), (11.55, 3.85), (17.55, 3.85),
    (5.85, 6.45), (11.55, 6.45), (17.55, 6.45),
    (5.85, 12.80), (11.55, 12.80), (17.58, 12.80), (23.25, 12.80),
]

Y_A1 = 13.80
X_S45 = 9.45

TABIQUES = [
    (0.00, 3.935, 22.10, 3.935, "T1"),
    (5.765, 0.00, 5.765, 3.935, "T1"),
    (11.65, 0.00, 11.65, 3.935, "T1"),
    (17.635, 0.00, 17.635, 3.935, "T1"),
    (0.00, 6.35, 8.025, 6.35, "T2"),
    (8.025, 6.35, 13.325, 6.35, "T1"),
    (15.635, 6.365, 22.475, 6.365, "T1"),
    (8.025, 6.35, 8.025, 11.085, "T2"),
    (0.00, 10.47, 4.38, 10.47, "T2"),
    (4.38, 11.085, 8.025, 11.085, "T2"),
    (8.025, 11.085, 13.325, 11.085, "T1"),
    (4.38, 10.47, 4.38, 13.625, "T1"),
    (0.00, 13.625, 4.38, 13.625, "T1"),
    (4.38, 12.715, 13.325, 12.715, "T1"),
    (5.965, 12.715, 5.965, LY, "T1"),
    (X_S45, 12.715, X_S45, LY, "T1"),
    (13.325, 6.35, 13.325, 16.045, "T1"),
    (13.325, 16.045, 13.325, LY, "T3"),
    (15.635, 16.045, 15.635, LY, "T3"),
    (13.325, 16.045, 15.635, 16.045, "T3"),
    (15.635, 6.365, 15.635, 16.045, "T1"),
    (15.635, Y_A1, 22.475, Y_A1, "T1"),
    (22.475, 6.60, 22.475, LY, "T3"),
    (22.475, 9.245, 25.40, 9.245, "T3"),
    (25.40, 6.60, 25.40, 9.245, "T3"),
    (28.795, 6.655, 28.795, 19.095, "T4"),
    (22.475, 19.095, 28.795, 19.095, "T4"),
    (25.40, 6.655, 28.795, 6.655, "T4"),
]

RECINTOS = {
    "S1": ("Laboratori – neteja de mostres", "INAGEA", (2.5, 8.4), "lab", "FT-2"),
    "S2": ("Magatzem-assecador de llavors", "INAGEA", (2.0, 12.0), "alm", "FT-1"),
    "S3": ("Laboratori amb finestra al pati", "INAGEA", (2.5, 16.5), "lab", "FT-1"),
    "S4": ("Magatzem de material", "INAGEA", (7.7, 16.0), "alm", "FT-1"),
    "S5": ("Magatzem de material", "INAGEA", (11.3, 16.0), "alm", "FT-1"),
    "S6": ("Magatzem d'equips", "INAGEA", (10.7, 8.7), "alm", "FT-1"),
    "D2": ("Distribuïdor INAGEA", "INAGEA", (9.0, 11.9), "nul", "FT-1"),
    "S9": ("Laboratori", "Biodiversitat", (19.0, 16.5), "lab", "FT-1"),
    "A1": ("Magatzem de col·leccions seques", "Biodiversitat", (19.0, 10.0), "alm", "FT-1"),
    "A2": ("Magatzem de col·leccions en etanol", "Biodiversitat", (25.6, 13.0), "alm", "FT-3"),
    "V1": ("Vestíbul d'independència (A2)", "Biodiversitat", (23.9, 7.9), "nul", "FT-3"),
    "S7": ("Magatzem general", "UIB", (2.9, 1.9), "alm", "FT-1"),
    "S8": ("Magatzem general", "UIB", (8.7, 1.9), "alm", "FT-1"),
    "A3": ("Magatzem general", "UIB", (14.6, 1.9), "alm", "FT-1"),
    "A4": ("Magatzem general", "UIB", (19.9, 1.9), "alm", "FT-1"),
    "D1": ("Distribuïdor central en «T»", "Comú", (11.0, 5.15), "nul", "FT-1"),
    "V2": ("Vestíbul d'independència (aparcament)", "Comú", (14.48, 17.6), "nul", "FT-1"),
}

# (codi, ubicació, amplada total de pas de fulles, classe, (x, y), orientació del mur)
PUERTAS = [
    ("P01", "D1 → S7", 0.90, "EI2 30-C5", (3.01, 3.935), "h"),
    ("P02", "D1 → S8", 0.90, "EI2 30-C5", (8.77, 3.935), "h"),
    ("P03", "D1 → A3", 0.90, "EI2 30-C5", (14.75, 3.935), "h"),
    ("P04", "D1 → A4", 0.90, "EI2 30-C5", (18.45, 3.935), "h"),
    ("P05", "D2 → S1", 0.90, "EI2 30-C5", (5.47, 11.085), "h"),
    ("P06", "D2 → S6", 0.90, "EI2 30-C5", (10.41, 11.085), "h"),
    ("P07", "D2 → S2", 0.90, "EI2 30-C5", (4.38, 11.82), "v"),
    ("P08", "D2 → S3", 0.90, "EI2 30-C5", (5.22, 12.715), "h"),
    ("P09", "D2 → S4", 0.90, "EI2 30-C5", (7.58, 12.715), "h"),
    ("P10", "D2 → S5", 0.90, "EI2 30-C5", (10.70, 12.715), "h"),
    ("P11", "D1 → D2", 1.00, "EI2 30-C5", (13.325, 11.90), "v"),
    ("P12", "D1 → A1", 0.90, "EI2 45-C5", (15.635, 12.95), "v"),
    ("P13", "D1 → S9", 0.90, "EI2 30-C5", (15.635, 15.32), "v"),
    ("P14", "D1 → V2 (2 fulles)", 1.40, "EI2 30-C5", (14.48, 16.045), "h"),
    ("P15", "V2 → aparcament (2 fulles, buit existent)", 1.40, "EI2 30-C5", (14.50, LY), "h"),
    ("P16", "Vestíbul de l'ascensor → V1 (buit existent)", 0.90, "EI2 60-C5", (24.36, 6.60), "h"),
    ("P17", "V1 → A2", 0.90, "EI2 90-C5", (23.09, 9.245), "h"),
    ("PE1", "D1 → pas al pati (existent, sortida 2)", 1.60, "existent", (0.0, 5.15), "v"),
    ("PE2", "D1 → vestíbul de l'escala (existent, sortida 1)", 1.20, "existent", (22.10, 5.10), "v"),
]

SALIDAS = {"S-1 escala protegida": ["PE2", "P16"], "S-2 pati interior": ["PE1"], "S-3 aparcament (V2)": ["P15"]}

HUECOS_PATIO = [("B1", "S1", 8.41, 2.00, 1.30), ("B2", "S3", 16.39, 2.00, 1.30)]
HUECO_AMPIT, HUECO_LLINDA = 1.10, 2.40


def ambito():
    return box(0, 0, LX, LY).difference(NUCLEO)


def pilares_poly():
    h = PILAR / 2
    return unary_union([box(x - h, y - h, x + h, y + h) for x, y in PILARES])


def tabiques_poly():
    return unary_union([LineString([(a, b), (c, d)]).buffer(GRUIX[t] / 2, cap_style=2, join_style=2)
                        for a, b, c, d, t in TABIQUES])


def _piezas(g):
    return list(g.geoms) if g.geom_type in ("MultiPolygon", "GeometryCollection") else [g]


def recintos():
    """{codi: (polígon útil, polígon a eixos)}"""
    piezas = _piezas(ambito().difference(tabiques_poly()).difference(pilares_poly()))
    lineas = [LineString([(a, b), (c, d)]) for a, b, c, d, t in TABIQUES if t != "T4"]
    ejes = list(polygonize(unary_union(lineas + [ambito().boundary])))
    out = {}
    for cod, (_, _, pt, _, _) in RECINTOS.items():
        p = Point(pt)
        u = [g for g in piezas if g.contains(p)]
        e = [g for g in ejes if g.contains(p)]
        if len(u) != 1 or len(e) != 1:
            raise ValueError(f"{cod}: {len(u)} útils, {len(e)} eixos")
        out[cod] = (u[0], e[0])
    return out


def longitud_tabiques():
    tot = {}
    for a, b, c, d, t in TABIQUES:
        tot[t] = tot.get(t, 0) + LineString([(a, b), (c, d)]).length
    return tot


if __name__ == "__main__":
    r = recintos()
    s = 0
    for k, (u, e) in r.items():
        s += u.area
        print(f"{k:3s} útil {u.area:7.2f}  eixos {e.area:7.2f}")
    print("total útil", round(s, 2), "lliure àmbit", round(ambito().difference(pilares_poly()).area, 2))
    print({k: round(v, 2) for k, v in longitud_tabiques().items()})
