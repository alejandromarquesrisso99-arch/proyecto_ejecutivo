"""Preus elementals, preus descompostos, amidaments i pressupost dels capítols
desenvolupats (fàbriques i envans; falsos sostres).

Fonts dels preus elementals:
  [CY] CYPE Ingenieros, Generador de Precios de la Construcción (base Espanya,
       consulta pública sense emplaçament, 15-12-2026). Codis originals.
  [PL] Saint-Gobain Placo/Isover, Tarifa de preus edificació 2025 (octubre 2025).
Els rendiments propis (marcats RP) s'han obtingut a partir de partides
anàlogues de CYPE i s'expliquen a la justificació de preus.
"""
import math
from collections import OrderedDict

import geometria as G
import calculos as C

CDC = 0.02          # costos directes complementaris (mitjans auxiliars), 2 %
CI = 0.03           # costos indirectes (art. 130 RGLCAP), 3 %

# codi: (unitat, descripció, preu, font)
ELEM = OrderedDict([
    # mà d'obra
    ("mo053", ("h", "Oficial 1a muntador de prefabricats interiors", 25.52, "CY")),
    ("mo100", ("h", "Ajudant muntador de prefabricats interiors", 23.59, "CY")),
    ("mo015", ("h", "Oficial 1a muntador de falsos sostres", 25.52, "CY")),
    ("mo082", ("h", "Ajudant muntador de falsos sostres", 23.59, "CY")),
    ("mo054", ("h", "Oficial 1a muntador d'aïllaments", 25.52, "CY")),
    ("mo020", ("h", "Oficial 1a construcció", 24.83, "CY")),
    ("mo113", ("h", "Peó ordinari construcció", 23.32, "CY")),
    ("mo047", ("h", "Oficial 1a muntador d'estructura metàl·lica", 25.84, "CY")),
    ("mo094", ("h", "Ajudant muntador d'estructura metàl·lica", 24.53, "CY")),
    # plaques
    ("mt12plk010aaead", ("m²", "Placa de guix laminat A (UNE-EN 520) 15 mm, vores afinades, tipus BA 15", 4.94, "CY/PL")),
    ("PL-PPF15", ("m²", "Placa de guix laminat DF (UNE-EN 520) 15 mm, resistent al foc, tipus PPF 15", 8.58, "PL")),
    ("PL-PPM15", ("m²", "Placa de guix laminat H1 (UNE-EN 520) 15 mm, hidròfuga, tipus PPM 15", 8.58, "PL")),
    # perfileria i accessoris
    ("mt12osk020a", ("m", "Canal d'acer galvanitzat Z140 de 70 mm (UNE-EN 14195)", 1.68, "CY")),
    ("mt12osk010a", ("m", "Muntant d'acer galvanitzat Z140 de 70 mm (UNE-EN 14195)", 2.07, "CY")),
    ("mt12plj020a", ("m", "Banda estanca autoadhesiva d'escuma de polietilè de cel·la tancada", 0.49, "CY")),
    ("PL-LM65", ("m²", "Panell semirígid de llana mineral 65 mm, no revestit, A1 (UNE-EN 13162)", 7.20, "PL")),
    ("mt12plt010a", ("u", "Cargol autoroscant de cap de trompeta 25 mm", 0.01, "CY")),
    ("mt12plt050d", ("u", "Cargol autoroscant de cap de trompeta 45 mm", 0.03, "CY")),
    ("mt12plt030b", ("u", "Cargol autoperforant xapa-xapa 13 mm", 0.02, "CY")),
    ("mt12psg082", ("u", "Fixació metàl·lica d'expansió per a formigó", 0.33, "CY")),
    ("mt12psg220", ("u", "Fixació de tac i cargol 5×27", 0.06, "CY")),
    ("mt12plj010a", ("m", "Cinta microperforada de paper per a juntes (UNE-EN 13963)", 0.06, "CY")),
    ("mt12plj010b", ("m", "Cinta de paper amb reforç metàl·lic per a cantonades (UNE-EN 14353)", 0.86, "CY")),
    ("mt12plm010a", ("kg", "Pasta d'assecat per a juntes, A2-s1,d0", 1.18, "CY")),
    ("mt12plm012ck", ("kg", "Pasta d'adormiment per a juntes amb additiu hidròfug", 1.37, "CY")),
    ("mt12plm012gj", ("kg", "Pasta d'adormiment per a juntes de sistemes resistents al foc, A1", 1.60, "CY")),
    # falsos sostres
    ("mt12ple010b", ("u", "Vareta roscada galvanitzada Ø6, 1000 mm", 0.93, "CY")),
    ("mt12ple020", ("u", "Forquilla de penjada per a perfil F-530", 0.30, "CY")),
    ("mt12plp010", ("m", "Perfil d'acer galvanitzat F-530 de 45×16 mm", 1.65, "CY")),
    ("mt12ple030", ("u", "Peça d'empalmament per a perfil F-530", 0.31, "CY")),
    ("mt12psg160a", ("m", "Perfil perimetral en U d'acer galvanitzat de 30 mm", 0.86, "CY")),
    ("mt12plk080a", ("u", "Trampilla de registre de plàstic blanc 130×235 mm amb marc", 10.03, "CY")),
    # llindes dels buits al pati
    ("mt07ala200c", ("kg", "Perfil laminat S275JR (sèrie UPN), treballat a taller", 2.45, "CY")),
    ("mt07ala011j", ("kg", "Platina d'acer laminat S275JR", 2.42, "CY")),
    ("mt27pfi010", ("l", "Imprimació antioxidant de fosfat de zinc", 4.80, "CY")),
    ("mq08sol020", ("h", "Equip de soldadura elèctrica i elements auxiliars", 3.42, "CY")),
    ("mt09mif010ka", ("t", "Morter industrial M-10 amb additiu hidròfug, a granel", 65.98, "CY")),
])

# Partides: codi -> dict(ut, curt, llarg, comp=[(elem, quantitat)], font_rend)
P = OrderedDict()


def partida(cod, ut, curt, llarg, comp, nota):
    P[cod] = dict(ut=ut, curt=curt, llarg=llarg, comp=comp, nota=nota)


# ------------------------------------------------------------ capítol 1
COMP_EST_70 = [("mt12plj020a", 0.90), ("mt12osk020a", 0.90), ("mt12osk010a", 2.90),
               ("mt12plt030b", 6.0)]
COMP_JUNTES_2C = [("mt12plt010a", 12.0), ("mt12plt050d", 26.0), ("mt12plj010a", 2.80),
                  ("mt12plj010b", 0.30)]

partida("04.01", "m²", "Envà T1 general 15+15/70/15+15 BA, LM, EI 90",
        "Envà de plaques de guix laminat de 130 mm de gruix total, amb estructura simple de canals i "
        "muntants d'acer galvanitzat de 70 mm amb muntants cada 400 mm (doble muntant a brancals de porta), "
        "dues plaques BA 15 per cara col·locades a trencajunt i panell de llana mineral de 65 mm a la cambra; "
        "des de la solera fins a la cara inferior del forjat. Classificació EI 90 i RA ≥ 55 dBA segons el "
        "catàleg del fabricant. Inclou banda estanca perimetral, replanteig, formació de brancals i llindes "
        "de porta, cantoneres, tractament de juntes amb nivell d'acabat Q2, reforços per a càrregues penjades "
        "i neteja. Totalment acabat i preparat per pintar.",
        COMP_EST_70 + [("mt12plk010aaead", 4.20), ("PL-LM65", 1.05)] + COMP_JUNTES_2C +
        [("mt12plm010a", 0.66), ("mo053", 0.360), ("mo100", 0.360), ("mo054", 0.040)],
        "RP: rendiment de mà d'obra a partir de CYPE FBY060 (2+2 plaques, 0,318 h/m²) incrementat un 13 % "
        "per altura > 3 m i muntants cada 400 mm; quantitat de perfileria calculada per a muntants a 400 mm "
        "amb altura de 3,85 m i doble muntant a brancals.")

partida("04.02", "m²", "Envà T2 de zona humida 2 PPM 15 + 2 BA 15, LM, EI 90",
        "Envà de plaques de guix laminat de 130 mm, com l'envà T1 però amb dues plaques hidròfugues H1 "
        "(PPM 15) a la cara del laboratori humit i dues plaques BA 15 a l'altra cara. Juntes de la cara "
        "humida amb pasta hidròfuga. Classificació EI 90 (en sistemes de doble placa la placa H1 substitueix "
        "la BA sense alterar la classificació, segons el fabricant). Inclou banda estanca, brancals, "
        "cantoneres, reforços i tractament de juntes Q2.",
        COMP_EST_70 + [("mt12plk010aaead", 2.10), ("PL-PPM15", 2.10), ("PL-LM65", 1.05)] + COMP_JUNTES_2C +
        [("mt12plm010a", 0.33), ("mt12plm012ck", 0.33), ("mo053", 0.370), ("mo100", 0.370), ("mo054", 0.040)],
        "RP: com 01.01, amb +0,01 h/m² per a la cura addicional de les juntes hidròfugues.")

partida("04.03", "m²", "Envà T3 resistent al foc 2 PPF 15 / 70 / 2 PPF 15, LM, EI 120",
        "Envà de plaques de guix laminat de 130 mm amb estructura de 70 mm i muntants cada 400 mm, dues "
        "plaques resistents al foc DF (PPF 15) per cara a trencajunt i llana mineral de 65 mm, des de la "
        "solera fins al forjat. Classificació EI 120 acreditada amb assaig UNE-EN 1364-1 i classificació "
        "UNE-EN 13501-2 del sistema complet. Inclou banda estanca, juntes amb pasta per a sistemes "
        "resistents al foc, cantoneres i formació de brancals per a portes EI2.",
        COMP_EST_70 + [("PL-PPF15", 4.20), ("PL-LM65", 1.05)] + COMP_JUNTES_2C +
        [("mt12plm012gj", 0.66), ("mo053", 0.400), ("mo100", 0.400), ("mo054", 0.040)],
        "RP: com 01.01 amb +0,04 h/m² pel major pes de la placa DF i el control de juntes.")

partida("04.04", "m²", "Trasdossat T4 autoportant M70 + 2 PPF 15 (magatzem d'etanol)",
        "Trasdossat autoportant lliure sobre mur existent, amb canals i muntants de 70 mm cada 400 mm separats "
        "10 mm del mur i dues plaques PPF 15 cap a l'interior del magatzem A2, des de la solera fins al "
        "forjat. Inclou banda estanca, ancoratges, cantoneres i tractament de juntes amb pasta per a sistemes "
        "resistents al foc.",
        COMP_EST_70 + [("PL-PPF15", 2.10), ("mt12plt010a", 6.0), ("mt12plt050d", 13.0),
                       ("mt12plj010a", 1.40), ("mt12plj010b", 0.15), ("mt12plm012gj", 0.33),
                       ("mo053", 0.240), ("mo100", 0.240)],
        "RP: rendiment a partir de CYPE RRY070/RRY077 (0,181–0,211 h/m², una placa) amb +15 % per la segona placa.")

partida("04.05", "m", "Segellat intumescent EI 120 de juntes d'envans resistents al foc",
        "Segellat de la junta entre l'envà o el trasdossat resistent al foc i el forjat, els murs o el nucli "
        "existents, amb farciment de llana mineral i massilla intumescent acrílica, garantint la classificació "
        "EI 120 de l'element (UNE-EN 1366-4).",
        [("CY-IOU030", 1.0)], "Partida CYPE IOU030 adoptada sencera (13,89 €/m).")

partida("04.06", "u", "Segellat EI 120 de pas de cables",
        "Segellat de pas de cables per envà resistent al foc, obertura fins a 100 cm², amb nòduls de llana de "
        "roca i massilla intumescent, EI 120.", [("CY-IOJ040", 1.0)], "Partida CYPE IOJ040 adoptada sencera.")

partida("04.07", "u", "Segellat EI de pas de canonada combustible amb collarí intumescent",
        "Segellat de pas de canonada de PVC/PP de fins a Ø 50 mm per envà resistent al foc, amb collarí "
        "intumescent a cada cara i segellador acrílic, EI 120 o superior.",
        [("CY-IOJ150", 1.0)], "Partida CYPE IOJ150 adoptada sencera.")

partida("04.08", "u", "Obertura de buit de 2,00 × 1,30 m al mur de bloc del pati, amb llinda",
        "Obertura de buit per a finestra al mur no portant de bloc de formigó de 20 cm que dona al pati: "
        "apuntalament provisional, col·locació prèvia de llinda de dos perfils UPN 120 (2,40 m, recolzament "
        "de 0,20 m per costat) units amb platines i rebuts amb morter M-10, tall amb disc i enderroc del "
        "bloc, massissat dels brancals i de l'ampit amb morter, i càrrega de runa a contenidor.",
        [("mt07ala200c", 64.3), ("mt07ala011j", 4.0), ("mt27pfi010", 0.30), ("mq08sol020", 0.50),
         ("mt09mif010ka", 0.06), ("mo047", 0.80), ("mo094", 0.80), ("mo020", 3.50), ("mo113", 5.50)],
        "RP: llinda 2 × UPN 120 (13,4 kg/m) × 2,40 m = 64,3 kg; mà d'obra estimada per a 2,60 m² de buit "
        "(enderroc manual amb disc, ≈ 2,1 h/m² de peó) i brancals; preus elementals CYPE FCA020.")

partida("04.09", "u", "Trampilla de registre en envà",
        "Trampilla de registre de plàstic de 130×235 mm encastada en envà, per a vàlvules i caixes de registre.",
        [("CY-FBY090", 1.0)], "Partida CYPE FBY090 adoptada sencera.")

# ------------------------------------------------------------ capítol 2
COMP_FT = [("mt12ple010b", 1.80), ("mt12ple020", 1.80), ("mt12plp010", 3.00), ("mt12ple030", 0.16),
           ("mt12psg082", 1.80), ("mt12psg160a", 0.40), ("mt12psg220", 0.80), ("mt12plt030b", 1.0)]

partida("05.01", "m²", "Fals sostre FT-1 continu de PGL, 1 × BA 15, a 2,70 m",
        "Fals sostre continu suspès, llis, a 2,70 m del paviment, amb estructura de perfils F-530 cada 500 mm "
        "penjats del forjat amb vareta roscada i forquilla cada 1,00 m (ancoratges metàl·lics), perfil "
        "perimetral en U i una placa BA 15 cargolada. Inclou replanteig, forats per a lluminàries, difusors i "
        "detectors, tractament de juntes Q2 i trobada amb els envans amb junta perimetral.",
        COMP_FT + [("mt12plk010aaead", 1.05), ("mt12plt010a", 10.0), ("mt12plj010a", 1.40),
                   ("mt12plm010a", 0.33), ("mo015", 0.472), ("mo082", 0.472)],
        "Composició i rendiment de CYPE RTC018; s'afegeixen ancoratges metàl·lics i perfil perimetral.")

partida("05.02", "m²", "Fals sostre FT-2 continu de PGL hidròfug, 1 × PPM 15 (H1)",
        "Fals sostre continu suspès com FT-1 amb placa hidròfuga H1 (PPM 15) i juntes amb pasta hidròfuga, "
        "per al laboratori de neteja de mostres S1.",
        COMP_FT + [("PL-PPM15", 1.05), ("mt12plt010a", 10.0), ("mt12plj010a", 1.40),
                   ("mt12plm012ck", 0.33), ("mo015", 0.472), ("mo082", 0.472)],
        "Com 02.01, canviant la placa i la pasta.")

partida("05.03", "m²", "Fals sostre FT-3 resistent al foc EI 120, 2 × PPF 15",
        "Fals sostre continu suspès amb resistència al foc EI 120 en el sentit interior → plènum, sistema "
        "assajat segons UNE-EN 1364-2 i classificat segons UNE-EN 13501-2: perfils F-530 cada 400 mm, penjats "
        "cada 0,80 m amb vareta roscada i ancoratges metàl·lics d'expansió (no plàstics), dues plaques PPF 15 "
        "a trencajunt, perfil perimetral fixat als envans EI 120 i segellat intumescent perimetral. Sense "
        "registres ni encastats que n'interrompin la continuïtat.",
        [("mt12ple010b", 3.20), ("mt12ple020", 3.20), ("mt12plp010", 2.70), ("mt12ple030", 0.20),
         ("mt12psg082", 3.20), ("mt12psg160a", 0.40), ("mt12plt030b", 2.0), ("PL-PPF15", 2.10),
         ("mt12plt010a", 10.0), ("mt12plt050d", 16.0), ("mt12plj010a", 1.40), ("mt12plm012gj", 0.66),
         ("mo015", 0.720), ("mo082", 0.720)],
        "RP: estructura densificada (perfils a 400 mm i penjades a 0,80 m) i +0,25 h/m² per la segona placa, "
        "sobre la base de CYPE RTC018. La configuració definitiva serà la de l'assaig que aporti el fabricant.")

partida("05.04", "u", "Trampilla de registre en fals sostre continu",
        "Trampilla de registre de plàstic de 130×235 mm en fals sostre continu de PGL.",
        [("CY-RTC019", 1.0)], "Partida CYPE RTC019 adoptada sencera.")

# partides CYPE adoptades senceres (preu unitari de la partida)
ADOPT = {"CY-IOU030": ("m", "Segellat de junta amb massilla intumescent (CYPE IOU030)", 13.89),
         "CY-IOJ040": ("u", "Segellat de pas de cables (CYPE IOJ040)", 53.03),
         "CY-IOJ150": ("u", "Segellat de pas de canonada combustible (CYPE IOJ150)", 68.21),
         "CY-FBY090": ("u", "Trampilla per a envà (CYPE FBY090)", 15.79),
         "CY-RTC019": ("u", "Trampilla per a fals sostre continu (CYPE RTC019)", 21.73)}
for k, (u, d, p) in ADOPT.items():
    ELEM[k] = (u, d, round(p / (1 + CDC), 4), "CY")   # el 2 % ja va inclòs a la partida original


def descompost(cod):
    """Retorna (línies, mat, mo, maq, cdc, ci, total) amb arrodoniment a 2 decimals per línia."""
    lin, mat, mo, maq = [], 0.0, 0.0, 0.0
    for e, q in P[cod]["comp"]:
        u, d, pr, f = ELEM[e]
        imp = round(q * pr, 2)
        lin.append((e, u, d, q, pr, imp))
        if e.startswith("mo"):
            mo += imp
        elif e.startswith("mq"):
            maq += imp
        else:
            mat += imp
    base = mat + mo + maq
    cdc = round(base * CDC, 2)
    ci = round((base + cdc) * CI, 2)
    return lin, round(mat, 2), round(mo, 2), round(maq, 2), cdc, ci, round(base + cdc + ci, 2)


def preu(cod):
    return descompost(cod)[-1]


# ------------------------------------------------------------ amidaments
H = 3.85    # altura lliure sòl–forjat adoptada (< 3,90 m)


def _seg_txt(a, b, c, d):
    return f"({a:.2f}; {b:.2f}) → ({c:.2f}; {d:.2f})"


def amidaments():
    """{partida: [(descripció línia, uts, llargada, amplada, alçada, parcial)]}"""
    from shapely.geometry import LineString
    A = OrderedDict((k, []) for k in P)
    tip = {"T1": "04.01", "T2": "04.02", "T3": "04.03", "T4": "04.04"}
    rec = G.recintos()

    def entre(seg):
        ln = LineString([(seg[0], seg[1]), (seg[2], seg[3])])
        costat = []
        for c, (u, _) in rec.items():
            if u.distance(ln) < 0.12:
                costat.append(c)
        return " | ".join(costat) if costat else "—"

    for s in G.TABIQUES:
        a, b, c, d, t = s
        L = math.hypot(c - a, d - b)
        A[tip[t]].append((f"Envà {entre(s)}", 1, L, None, H, L * H))
    # segellats de junta: coronació de T3 i T4 + trobades verticals amb murs/nucli
    vor = G.ambito().boundary
    for a, b, c, d, t in G.TABIQUES:
        if t in ("T3", "T4"):
            L = math.hypot(c - a, d - b)
            A["04.05"].append((f"Coronació {t} {_seg_txt(a, b, c, d)}", 1, L, None, None, L))
    n_vert = 0
    from shapely.geometry import Point
    for a, b, c, d, t in G.TABIQUES:
        if t == "T3":
            for x, y in ((a, b), (c, d)):
                if vor.distance(Point(x, y)) < 0.06:
                    n_vert += 1
    A["04.05"].append(("Trobades verticals de T3 amb murs i nucli existents", n_vert, H, None, None, n_vert * H))
    A["04.05"].append(("Trobades verticals del trasdossat T4 (cantonades A2)", 3, H, None, None, 3 * H))
    A["04.06"].append(("Passos de cables a V1, A2 i V2 (detecció, enllumenat, CO2, dades)", 8, None, None, None, 8))
    A["04.07"].append(("Passos de canonades (rentaulls, extracció de condensats)", 4, None, None, None, 4))
    for cod, recinte, yc, w, hh in G.HUECOS_PATIO:
        A["04.08"].append((f"Buit {cod} al laboratori {recinte}", 1, None, None, None, 1))
    A["04.09"].append(("Registres de vàlvules en laboratoris S1, S3 i S9", 6, None, None, None, 6))
    # sostres
    ft = {"FT-1": "05.01", "FT-2": "05.02", "FT-3": "05.03"}
    for c, (u, _) in rec.items():
        f = G.RECINTOS[c][4]
        A[ft[f]].append((f"{c} {G.RECINTOS[c][0]}", 1, None, None, None, u.area))
    tram = {"D1": 6, "S1": 2}
    for c in rec:
        f = G.RECINTOS[c][4]
        n = tram.get(c, 0 if f == "FT-3" or c == "V2" else 1)
        if n:
            A["05.04"].append((f"{c}", n, None, None, None, n))
    return A


def total_amidament(cod):
    return round(sum(l[-1] for l in amidaments()[cod]), 2)


CAPITOLS = OrderedDict([
    ("04", ("FÀBRIQUES I ENVANS", ["04.01", "04.02", "04.03", "04.04", "04.05", "04.06", "04.07", "04.08", "04.09"])),
    ("05", ("FALSOS SOSTRES", ["05.01", "05.02", "05.03", "05.04"])),
])


def pressupost():
    out = OrderedDict()
    for cap, (nom, parts) in CAPITOLS.items():
        files = []
        for p in parts:
            q = total_amidament(p)
            pu = preu(p)
            files.append((p, P[p]["ut"], P[p]["curt"], q, pu, round(q * pu, 2)))
        out[cap] = (nom, files, round(sum(f[-1] for f in files), 2))
    return out


if __name__ == "__main__":
    for k in P:
        lin, mat, mo, maq, cdc, ci, tot = descompost(k)
        print(k, P[k]["ut"], f"mat {mat:7.2f} mo {mo:6.2f} maq {maq:5.2f} cdc {cdc:5.2f} ci {ci:5.2f} = {tot:8.2f}")
    for cap, (nom, files, tot) in pressupost().items():
        print(cap, nom, tot)
        for f in files:
            print("   ", f)
