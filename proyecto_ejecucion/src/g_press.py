"""Capítol 6: Amidaments i pressupost."""
import pressupost as PR
from docbase import fmt, eur
from dades import tot

# Capítols del Projecte Bàsic (PEM per mòdul, novembre 2026)
PB_CAP = [
    ("01", "Enderrocs i treballs previs", 32595.16),
    ("02", "Sanejament i moviment de terres", 38592.67),
    ("03", "Paviments", 79271.43),
    ("04", "Fàbriques i envans (PB: particions de PGL)", 93874.06),
    ("05", "Falsos sostres", 45633.22),
    ("06", "Fusteria", 67797.93),
    ("07", "Revestiments i pintura", 25554.61),
    ("08", "Fontaneria", 29987.55),
    ("09", "Climatització i ventilació", 135595.88),
    ("10", "Electricitat i il·luminació", 100393.09),
    ("11", "Telecomunicacions", 18774.81),
    ("12", "Protecció contra incendis", 76924.58),
    ("13", "Gestió de residus", 9387.41),
    ("14", "Seguretat i salut", 12777.30),
    ("15", "Control de qualitat", 6258.27),
]

_U = ["zero", "un", "dos", "tres", "quatre", "cinc", "sis", "set", "vuit", "nou", "deu", "onze", "dotze", "tretze",
      "catorze", "quinze", "setze", "disset", "divuit", "dinou"]
_D = {20: "vint", 30: "trenta", 40: "quaranta", 50: "cinquanta", 60: "seixanta", 70: "setanta", 80: "vuitanta", 90: "noranta"}


def _menys100(n):
    if n < 20:
        return _U[n]
    d, u = divmod(n, 10)
    if u == 0:
        return _D[d * 10]
    return _D[d * 10] + ("-i-" if d == 2 else "-") + _U[u]


def _menys1000(n):
    c, r = divmod(n, 100)
    s = ""
    if c == 1:
        s = "cent"
    elif c > 1:
        s = _U[c] + "-cents"
    if r:
        s = (s + " " if s else "") + _menys100(r)
    return s or "zero"


def lletres(n):
    n = int(n)
    if n >= 1000000:
        m, r = divmod(n, 1000000)
        s = "un milió" if m == 1 else lletres(m) + " milions"
        return s + (" " + lletres(r) if r else "")
    if n < 1000:
        return _menys1000(n)
    m, r = divmod(n, 1000)
    s = "mil" if m == 1 else _menys1000(m) + " mil"
    return s + (" " + _menys1000(r) if r else "")


def import_lletres(x):
    e = int(x)
    c = int(round((x - e) * 100))
    if c == 100:
        e, c = e + 1, 0
    s = ("un euro" if e == 1 else lletres(e) + " euros")
    if c:
        s += " amb " + ("un cèntim" if c == 1 else lletres(c) + " cèntims")
    return s.upper()


def resum_global():
    press = tot()["press"]
    nou = {k: v[2] for k, v in press.items()}
    files = []
    for cod, nom, imp in PB_CAP:
        if cod in nou:
            files.append((cod, nom.split(" (")[0], imp, nou[cod], "Amidament real i preus descompostos"))
        elif cod == "01":
            v = round(imp - press["04"][1][7][5], 2)   # obertures de buits passen al capítol 04
            files.append((cod, nom, imp, v, "Es descompta l'obertura dels buits B1 i B2, ara a la partida 04.08"))
        else:
            files.append((cod, nom, imp, imp, "Valoració del Projecte Bàsic"))
    pem = round(sum(f[3] for f in files), 2)
    gg = round(pem * 0.13, 2)
    bi = round(pem * 0.06, 2)
    pbl = round(pem + gg + bi, 2)
    iva = round(pbl * 0.21, 2)
    return files, pem, gg, bi, pbl, iva, round(pbl + iva, 2)


def pressupost(D):
    d = tot()
    press = d["press"]
    amid = d["amid"]

    D.h("6. Amidaments i pressupost", 1)
    D.h("6.1 Criteris de valoració i fonts de preus", 2)
    D.ll([("Abast:", "es valoren amb amidament real i preus descompostos els capítols 04 (fàbriques i envans) i 05 "
                     "(falsos sostres). La resta de capítols mantenen la valoració del Projecte Bàsic."),
          ("Amidament:", "s'ha fet sobre el model geomètric de la planta reformada, el mateix que s'ha utilitzat per a les "
                         "superfícies i els recorreguts. És un model digital dels plànols del Projecte Bàsic amb els "
                         "ajustos de l'apartat 1.5 de la memòria. Els envans s'amiden a eixos, per l'altura de solera a "
                         "forjat de 3,85 m, sense deduir buits ≤ 4 m². Els sostres s'amiden per la superfície útil de cada recinte."),
          ("Preus elementals:", "mà d'obra, materials i maquinària de la base pública del Generador de Preus de CYPE "
                                "Ingenieros, consultada el 15-12-2026, per a les partides de referència RTC018, FBY060, "
                                "FBY090, RTC019, IOU030, IOJ040, IOJ150 i FCA020. Les plaques DF i H1 i la llana mineral de "
                                "65 mm, que no surten a les partides per defecte de CYPE, s'han pres de la tarifa "
                                "Isover-Placo 2025. La placa BA 15 té el mateix preu a les dues fonts (4,94 €/m²), cosa "
                                "que confirma que són coherents."),
          ("Preus descompostos:", "composició i rendiments propis, adaptats a les solucions del projecte (doble placa, "
                                  "muntants @400 i altura de 3,85 m) a partir de les partides de referència, tal com "
                                  "s'explica a cada partida. Inclouen un 2 % de costos directes complementaris (mitjans "
                                  "auxiliars) i un 3 % de costos indirectes (art. 130 del RGLCAP)."),
          ("Localització:", "la consulta pública de CYPE no permet seleccionar l'emplaçament sense registre. Els preus "
                            "corresponen a la mitjana estatal. A Mallorca cal esperar un sobrecost per transport i "
                            "insularitat, estimat entre un 5 i un 10 %, que es pot absorbir amb la baixa habitual de "
                            "licitació. No s'aplica cap coeficient per no introduir una dada no contrastada (annex 1, H7).")])

    # ---------------------------------------------------------------- elementals
    D.h("6.2 Quadre de preus elementals", 2)
    usats = []
    for k in PR.P:
        for e, q in PR.P[k]["comp"]:
            if e not in usats:
                usats.append(e)
    grups = [("Mà d'obra", lambda e: e.startswith("mo")), ("Maquinària", lambda e: e.startswith("mq")),
             ("Materials", lambda e: not e.startswith(("mo", "mq", "CY-"))),
             ("Partides de referència adoptades senceres (cost directe sense el 2 %)", lambda e: e.startswith("CY-"))]
    for nom, fil in grups:
        files = [[e, PR.ELEM[e][0], PR.ELEM[e][1], PR.ELEM[e][2], PR.ELEM[e][3]] for e in usats if fil(e)]
        if files:
            D.taula(["Codi", "Ut.", "Descripció", "Preu (€)", "Font"], files, amples=[2.7, 0.9, 10.0, 1.6, 1.5],
                    alinea="lllrc", size=8, titol=f"Preus elementals – {nom}")
    D.p("Font: CY = CYPE Generador de Preus (base Espanya, 15-12-2026); PL = tarifa Isover-Placo 2025.", size=8.5, italic=True)

    # ---------------------------------------------------------------- descompostos
    D.h("6.3 Quadre de preus descompostos (quadre de preus núm. 2)", 2)
    for k, p in PR.P.items():
        lin, mat, mo, maq, cdc, ci, totp = PR.descompost(k)
        D.h(f"{k} · {p['ut']} · {p['curt']}", 4)
        D.p(p["llarg"], size=9)
        files = [[e, u, dsc, fmt(q, 3), pr, imp] for e, u, dsc, q, pr, imp in lin]
        base = mat + mo + maq
        files += [["", "", "Subtotal materials", "", "", mat], ["", "", "Subtotal mà d'obra", "", "", mo]]
        if maq:
            files.append(["", "", "Subtotal maquinària", "", "", maq])
        files += [["", "%", "Costos directes complementaris (mitjans auxiliars)", "2,000", base, cdc],
                  ["", "%", "Costos indirectes", "3,000", base + cdc, ci]]
        n = len(lin)
        D.taula(["Codi", "Ut.", "Descripció", "Rend.", "Preu", "Import"], files, amples=[2.6, 0.9, 8.4, 1.4, 1.5, 1.6],
                alinea="lllrrr", size=7.5, total=["", p["ut"], "PREU TOTAL DE LA PARTIDA", "", "", totp],
                negretes=tuple(range(n, len(files))))
        D.p("Justificació del rendiment: " + p["nota"], size=8.5, italic=True)

    # ---------------------------------------------------------------- amidaments
    D.h("6.4 Amidaments", 2)
    for cap, (nom, files, totc) in press.items():
        D.h(f"Capítol {cap}. {nom.capitalize()}", 3)
        for cod, ut, curt, q, pu, imp in files:
            D.h(f"{cod} · {ut} · {curt}", 4)
            rows = []
            for desc, n, llarg, ampl, alt, parc in amid[cod]:
                rows.append([desc, str(n), fmt(llarg) if llarg else "", fmt(ampl) if ampl else "",
                             fmt(alt) if alt else "", parc])
            D.taula(["Descripció", "Uts.", "Llarg.", "Ampl.", "Alt.", "Parcial"], rows,
                    amples=[8.2, 1.2, 1.7, 1.7, 1.7, 2.0], alinea="lrrrrr", size=7.5,
                    total=["Total amidament", "", "", "", "", q])

    # ---------------------------------------------------------------- pressupost
    D.h("6.5 Pressupost dels capítols desenvolupats", 2)
    for cap, (nom, files, totc) in press.items():
        rows = [[cod, ut, curt, q, pu, imp] for cod, ut, curt, q, pu, imp in files]
        D.taula(["Codi", "Ut.", "Descripció", "Amidament", "Preu (€)", "Import (€)"], rows,
                amples=[1.4, 0.9, 8.4, 2.0, 1.8, 2.2], alinea="lllrrr", size=8,
                total=["", "", f"TOTAL CAPÍTOL {cap}", "", "", totc], titol=f"Capítol {cap}. {nom.capitalize()}")

    D.h("6.5.1 Desglossament per naturalesa del cost", 3)
    rows = []
    tt = [0, 0, 0, 0]
    for cap, (nom, files, totc) in press.items():
        m = mo = aux = 0
        for cod, ut, curt, q, pu, imp in files:
            lin, a, b, c, cdc, ci, tp = PR.descompost(cod)
            f = imp / tp
            m += a * f
            mo += b * f
            aux += (c + cdc + ci) * f
        rows.append([f"{cap} {nom.capitalize()}", m, mo, aux, totc])
        for i, v in enumerate((m, mo, aux, totc)):
            tt[i] += v
    rows.append(["Total", *tt])
    rows = [[r[0]] + [fmt(v) for v in r[1:]] for r in rows[:-1]] + [["Total"] + [fmt(v) for v in tt]]
    D.taula(["Capítol", "Materials (€)", "Mà d'obra (€)", "Costos auxiliars i indirectes (€)", "Total (€)"], rows[:-1],
            amples=[5.0, 2.8, 2.8, 3.4, 2.7], alinea="lrrrr", total=rows[-1],
            titol="Desglossament dels capítols 04 i 05 per naturalesa del cost")
    D.p(f"La mà d'obra representa el {fmt(tt[1] / tt[3] * 100, 1)} % del cost dels dos capítols. És un valor habitual en "
        "sistemes secs, en què els materials són industrials i el valor afegit és sobretot el muntatge. Els costos "
        "auxiliars inclouen els mitjans auxiliars (2 %) i els costos indirectes (3 %).")

    # ---------------------------------------------------------------- quadre 1
    D.h("6.6 Quadre de preus núm. 1 (en lletra)", 2)
    rows = []
    for k, p in PR.P.items():
        pu = PR.preu(k)
        rows.append([k, p["ut"], p["curt"], fmt(pu), import_lletres(pu)])
    D.taula(["Codi", "Ut.", "Designació", "Preu (€)", "En lletra"], rows, amples=[1.3, 0.9, 6.6, 1.7, 6.2],
            alinea="lllrl", size=7.5, titol="Quadre de preus núm. 1")

    # ---------------------------------------------------------------- resum
    files, pem, gg, bi, pbl, iva, total = resum_global()
    D.h("6.7 Resum general del pressupost", 2)
    rows = [[c, n, a, b, nota] for c, n, a, b, nota in files]
    D.taula(["Cap.", "Capítol", "PB (€)", "PE (€)", "Origen"], rows, amples=[1.0, 4.9, 2.3, 2.3, 6.2], alinea="llrrl",
            size=8, total=["", "Pressupost d'execució material (PEM)", sum(f[2] for f in files), pem, ""],
            titol="Resum per capítols: Projecte Bàsic (PB) i Projecte d'Execució (PE)")
    D.taula(["Concepte", "Import (€)"], [
        ["Pressupost d'execució material (PEM)", pem],
        ["Despeses generals (13 %)", gg],
        ["Benefici industrial (6 %)", bi],
        ["Pressupost base de licitació sense IVA", pbl],
        ["IVA (21 %)", iva],
    ], amples=[10.5, 4.0], alinea="lr", total=["PRESSUPOST BASE DE LICITACIÓ (IVA inclòs)", total],
        titol="Resum general")
    D.p(f"El pressupost base de licitació, IVA inclòs, és de **{import_lletres(total).lower()}** ({eur(total)}).")
    D.p(f"Els capítols 04 i 05 passen de {eur(93874.06 + 45633.22)} a {eur(press['04'][2] + press['05'][2])}. El "
        "Projecte Bàsic repartia el PEM per mòdul entre capítols amb percentatges estàndard. Aquest repartiment "
        "sobrevalora les particions seques d'una planta amb pocs recintes. Amb l'amidament real, el cost dels envans "
        f"és de {fmt(PR.preu('04.01'))} €/m² en el tipus general i de {fmt(PR.preu('04.03'))} €/m² en el resistent al "
        f"foc, i el del fals sostre va de {fmt(PR.preu('05.01'))} a {fmt(PR.preu('05.03'))} €/m², valors coherents amb el mercat actual. La reducció es trasllada al PEM global i no es compensa "
        "augmentant els altres capítols, que encara no s'han amidat. Quan es desenvolupin, el PEM s'ajustarà.")
    return pem, total
