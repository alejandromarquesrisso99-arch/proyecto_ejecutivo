"""Modelo geométrico de la propuesta de distribución.

Coordenadas en metros, origen en la esquina interior SO de la zona de actuación
(cara interior del muro oeste y del muro sur contra el terreno). Eje X hacia el
este de plano, eje Y hacia el norte de plano.

Geometría existente tomada del levantamiento del estado actual:
  - Rectángulo interior libre 28,85 x 19,15 m.
  - Núcleo de escalera y montacargas en la esquina SE: x 22,10-28,85, y 0-6,60.
  - Retícula de pilares (ejes X): 5,85 · 11,55 · 17,55 · 22,10 ; (ejes Y): 3,85 · 6,60 · 12,80.
  - Puerta existente al pasillo general del edificio en el muro oeste (y 4,00-5,60).
  - Puerta del núcleo en su cara oeste (y 4,70-6,10).
  - Hueco existente al aparcamiento en el muro norte (x 13,70-15,30).
  - Hueco existente en la cara norte del núcleo (x 23,60-25,10), a cegar.

Todo lo anterior se contrastará con el DWG base al dibujar los planos; los
valores de este módulo son los que alimentan superficies, mediciones y
comprobaciones del DB-SI, de modo que un cambio aquí se propaga a todo el
documento al regenerarlo.
"""
from shapely.geometry import box, LineString, Point, Polygon
from shapely.ops import unary_union, polygonize

# ----------------------------------------------------------------------------
# Parámetros generales
# ----------------------------------------------------------------------------
LX, LY = 28.85, 19.15          # dimensiones interiores libres
H_LIBRE = 3.85                 # altura libre suelo-forjado de cálculo (H1)
H_FT = 2.90                    # cota inferior de falso techo
E_TAB = 0.12                   # espesor de los tabiques proyectados (120 mm)
PILAR = 0.45                   # pilares de 45 x 45 cm
NUCLEO = box(22.10, 0.00, LX, 6.60)

PILARES_X = [5.85, 11.55, 17.55, 22.10]
PILARES = [
    (5.85, 3.85), (11.55, 3.85), (17.55, 3.85),
    (5.85, 6.60), (11.55, 6.60), (17.55, 6.60),
    (5.85, 12.80), (11.55, 12.80), (17.55, 12.80), (22.10, 12.80),
]
# pilares embebidos en el muro perimetral (no restan superficie)

# ----------------------------------------------------------------------------
# Tabiques proyectados: (x1, y1, x2, y2, tipo)
#   TA  tabique general       2xBA12,5 + M70 + LM + 2xBA12,5   EI 60
#   TF  tabique cortafuego    2xDF12,5 + M70 + LM + 2xDF12,5   EI 120
#   TH  tabique recinto húmedo 2xH1 12,5 (cara húmeda) + M70 + LM + 2xBA12,5  EI 60
# ----------------------------------------------------------------------------
TABIQUES = [
    # Banda sur: almacenes comunes, cuarto de CO2 y sala de etanol
    (0.00, 3.85, 10.00, 3.85, "TA"),
    (10.00, 3.85, 22.10, 3.85, "TF"),
    (5.85, 0.00, 5.85, 3.85, "TA"),
    (10.00, 0.00, 10.00, 3.85, "TF"),
    (12.00, 0.00, 12.00, 3.85, "TF"),
    # Cara norte del pasillo general P-1
    (0.00, 6.60, 5.85, 6.60, "TH"),
    (7.75, 6.60, 20.20, 6.60, "TA"),
    # Laboratorios INAGEA junto al patio
    (0.00, 12.80, 5.85, 12.80, "TH"),
    (5.85, 6.60, 5.85, 12.80, "TH"),
    (5.85, 12.80, 5.85, 19.15, "TA"),
    # Pasillo P-2 y bloque de almacenes INAGEA
    (7.75, 6.60, 7.75, 17.25, "TA"),
    (7.75, 9.70, 13.40, 9.70, "TA"),
    (7.75, 12.80, 13.40, 12.80, "TA"),
    (7.75, 15.20, 13.40, 15.20, "TA"),
    (7.75, 17.25, 13.40, 17.25, "TA"),
    (13.40, 6.60, 13.40, 16.75, "TA"),
    # Vestíbulo de independencia VI-N (aparcamiento)
    (13.40, 16.75, 13.40, 19.15, "TF"),
    (13.40, 16.75, 15.80, 16.75, "TF"),
    (15.80, 16.75, 15.80, 19.15, "TF"),
    # Almacenes comunes centrales y sala de trabajo
    (16.80, 6.60, 16.80, 12.80, "TA"),
    (13.40, 12.80, 20.20, 12.80, "TA"),
    (20.20, 6.60, 20.20, 19.15, "TA"),
    # Pasillo P-3, colecciones secas y laboratorio de Biodiversidad
    (22.10, 6.60, 22.10, 13.70, "TF"),
    (22.10, 13.70, LX, 13.70, "TF"),
    (22.10, 13.70, 22.10, 14.60, "TA"),
    (20.20, 14.60, 22.10, 14.60, "TA"),
]

# ----------------------------------------------------------------------------
# Recintos: código -> (nombre, grupo, punto interior, uso SI, techo)
#   uso SI: 'lab' 5 m2/p, 'alm' 40 m2/p, 'trab' 10 m2/p (zona de trabajo
#   asimilable a uso administrativo), 'nulo' ocupación nula
#   techo: FT-1 continuo PYL, FT-2 continuo H1, FT-3 registrable,
#          FT-4 autoportante EI 90, '-' sin falso techo
# ----------------------------------------------------------------------------
RECINTOS = {
    "LB-1": ("Laboratorio de limpieza de muestras", "INAGEA", (3.0, 9.7), "lab", "FT-2"),
    "LB-2": ("Laboratorio", "INAGEA", (3.0, 16.0), "lab", "FT-1"),
    "AI-1": ("Almacén", "INAGEA", (10.5, 8.15), "alm", "FT-3"),
    "AI-2": ("Almacén", "INAGEA", (10.5, 11.25), "alm", "FT-3"),
    "AI-3": ("Almacén", "INAGEA", (10.5, 14.0), "alm", "FT-3"),
    "AS-1": ("Almacén de semillas", "INAGEA", (10.5, 16.2), "alm", "FT-3"),
    "LB-3": ("Laboratorio", "Biodiversidad", (25.0, 16.5), "lab", "FT-1"),
    "CS-1": ("Sala de colecciones secas", "Biodiversidad", (25.5, 10.3), "alm", "FT-3"),
    "CE-1": ("Sala de colecciones en etanol", "Biodiversidad", (17.0, 1.9), "alm", "FT-4"),
    "RC-1": ("Recinto de botellas de CO2", "Biodiversidad", (11.0, 1.9), "nulo", "-"),
    "AC-1": ("Almacén", "Común", (2.9, 1.9), "alm", "FT-3"),
    "AC-2": ("Almacén", "Común", (7.9, 1.9), "alm", "FT-3"),
    "AC-3": ("Almacén", "Común", (15.1, 9.7), "alm", "FT-3"),
    "AC-4": ("Almacén", "Común", (18.5, 9.7), "alm", "FT-3"),
    "ST-1": ("Sala de trabajo compartida y cuarto técnico", "Común", (16.8, 15.0), "trab", "FT-1"),
    "P-1": ("Pasillo general (recorrido del edificio)", "Circulación", (11.0, 5.2), "nulo", "FT-3"),
    "P-2": ("Pasillo a la salida norte", "Circulación", (6.8, 12.0), "nulo", "FT-3"),
    "P-3": ("Pasillo de Biodiversidad", "Circulación", (21.15, 10.0), "nulo", "FT-3"),
    "VI-N": ("Vestíbulo de independencia del aparcamiento", "Circulación", (14.6, 18.0), "nulo", "FT-1"),
}

# Límites virtuales (sin tabique) que separan tramos de circulación
LIMITES = [(5.85, 6.60, 7.75, 6.60), (20.20, 6.60, 22.10, 6.60)]

# Puertas: (código, recinto origen -> destino, ancho de hoja, clase, situación (x,y))
PUERTAS = [
    ("PE-1", "Pasillo general del edificio -> P-1 (existente, se mantiene)", 1.20, "existente, revisar herraje", (0.0, 4.8)),
    ("PN-1", "P-1 -> núcleo de escalera (sustituye a la existente)", 1.50, "EI2 60-C5, 2 hojas", (22.10, 5.4)),
    ("PV-1", "P-2 -> VI-N", 0.90, "EI2 30-C5", (13.40, 18.2)),
    ("PV-2", "VI-N -> aparcamiento (sustituye a la existente)", 0.90, "EI2 30-C5", (14.5, 19.15)),
    ("PL-1", "P-2 -> LB-1", 0.90, "EI2 30-C5", (5.85, 7.6)),
    ("PL-2", "P-2 -> LB-2", 0.90, "EI2 30-C5", (5.85, 14.0)),
    ("PL-3", "P-3 -> LB-3", 0.90, "EI2 30-C5", (21.15, 14.60)),
    ("PA-1", "P-2 -> AI-1", 0.80, "EI2 30-C5", (7.75, 8.15)),
    ("PA-2", "P-2 -> AI-2", 0.80, "EI2 30-C5", (7.75, 11.25)),
    ("PA-3", "P-2 -> AI-3", 0.80, "EI2 30-C5", (7.75, 14.0)),
    ("PA-4", "P-2 -> AS-1", 0.80, "EI2 30-C5", (7.75, 16.2)),
    ("PA-5", "P-1 -> AC-1", 0.80, "EI2 30-C5", (3.0, 3.85)),
    ("PA-6", "P-1 -> AC-2", 0.80, "EI2 30-C5", (8.0, 3.85)),
    ("PA-7", "P-1 -> AC-3", 0.80, "EI2 30-C5", (15.1, 6.60)),
    ("PA-8", "P-1 -> AC-4", 0.80, "EI2 30-C5", (18.5, 6.60)),
    ("PC-1", "P-3 -> CS-1", 0.90, "EI2 45-C5", (22.10, 10.3)),
    ("PC-2", "P-1 -> CE-1", 0.90, "EI2 90-C5 (requisito del promotor)", (17.0, 3.85)),
    ("PC-3", "P-1 -> RC-1", 0.90, "EI2 60-C5", (11.0, 3.85)),
    ("PT-1", "P-3 -> ST-1", 0.90, "EI2 30-C5", (20.20, 13.70)),
]

# Cegado del hueco existente núcleo -> zona (fábrica de ladrillo, EI 240 con guarnecido)
CEGADO = (23.60, 6.60, 25.10, 6.60)
# Huecos nuevos al patio en el muro oeste (laboratorios LB-1 y LB-2)
HUECOS_PATIO = [("HP-1", 0.0, 8.60, 2.00, 1.30), ("HP-2", 0.0, 15.00, 2.00, 1.30)]
HUECO_ALFEIZAR, HUECO_DINTEL = 1.20, 2.50


def ambito():
    return box(0, 0, LX, LY).difference(NUCLEO)


def pilares_poly():
    h = PILAR / 2
    return unary_union([box(x - h, y - h, x + h, y + h) for x, y in PILARES])


def tabiques_poly():
    segs = [LineString([(a, b), (c, d)]).buffer(E_TAB / 2, cap_style=2, join_style=2)
            for a, b, c, d, _ in TABIQUES]
    return unary_union(segs)


def _piezas(g):
    return list(g.geoms) if g.geom_type in ("MultiPolygon", "GeometryCollection") else [g]


def recintos():
    """Devuelve {codigo: (poligono_util, poligono_ejes)}."""
    from shapely.ops import split
    piezas = _piezas(ambito().difference(tabiques_poly()).difference(pilares_poly()))
    for a, b, c, d in LIMITES:
        corte = LineString([(a - E_TAB, b), (c + E_TAB, d)])
        nuevas = []
        for g in piezas:
            nuevas += [p for p in _piezas(split(g, corte)) if p.geom_type == "Polygon"]
        piezas = nuevas
    lineas = [LineString([(a, b), (c, d)]) for a, b, c, d, _ in TABIQUES]
    lineas += [LineString([(a, b), (c, d)]) for a, b, c, d in LIMITES]
    ejes = list(polygonize(unary_union(lineas + [ambito().boundary])))
    out = {}
    for cod, (_, _, pt, _, _) in RECINTOS.items():
        p = Point(pt)
        util = [g for g in piezas if g.contains(p)]
        eje = [g for g in ejes if g.contains(p)]
        if len(util) != 1 or len(eje) != 1:
            raise ValueError(f"Recinto {cod}: no se identifica un único polígono")
        out[cod] = (util[0], eje[0])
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
        print(f"{k:5s} útil {u.area:7.2f}  ejes {e.area:7.2f}")
    print("total útil", round(s, 2), "ámbito libre", round(ambito().difference(pilares_poly()).area, 2))
    print(longitud_tabiques())
