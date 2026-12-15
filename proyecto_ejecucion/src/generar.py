"""Genera el Projecte d'Execució (DOCX + PDF) en dues passades: la primera
serveix per situar els títols a les pàgines del PDF i la segona escriu
l'índex amb els números de pàgina reals."""
import os
import re
import subprocess
import sys

from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

import docbase as B
from docbase import Doc, fmt, eur
import g_mem
import g_annex
import g_plec
import g_press

ARREL = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SORTIDA = os.path.join(ARREL, "proyecto_ejecucion", "salida")
FIRMA = os.path.join(ARREL, "firma.PNG")
NOM = "Projecte_Execucio_Alejandro_Marques_Risso"
TITOL_CURT = "Projecte d'Execució · Reforma parcial del soterrani del Complex R+D+I (ParcBIT)"
DATA = "Palma, desembre de 2026"


class DocTOC(Doc):
    def __init__(self, ref):
        super().__init__(ref)
        self.titols = []

    def h(self, text, lvl=1):
        if lvl <= 3:
            self.titols.append((lvl, text))
        return super().h(text, lvl)


def portada(D):
    d = D.d
    s = d.sections[0]
    s.different_first_page_header_footer = True
    for _ in range(3):
        d.add_paragraph()
    p = d.add_paragraph()
    r = p.add_run("UNIVERSITAT DE LES ILLES BALEARS · 22425 PROJECTES INDUSTRIALS · CURS 2026/27")
    r.font.size = Pt(9)
    r.font.color.rgb = B.GRIS
    r.bold = True
    t = d.add_table(rows=1, cols=1)
    c = t.cell(0, 0)
    B._shade(c, B.ACCENT_HEX)
    B._cell_margins(t, 400, 400, 300, 300)
    par = c.paragraphs[0]
    r = par.add_run("PROJECTE D'EXECUCIÓ")
    r.font.size = Pt(30)
    r.bold = True
    r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    par2 = c.add_paragraph()
    r = par2.add_run("Reforma parcial de la planta soterrani del Complex Balear d'R+D+I (ParcBIT) per a laboratoris "
                     "i magatzems de recerca")
    r.font.size = Pt(15)
    r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    par3 = c.add_paragraph()
    r = par3.add_run("Desenvolupament: fàbriques i envans · falsos sostres · DB-SI · pressupost")
    r.font.size = Pt(11)
    r.italic = True
    r.font.color.rgb = RGBColor(0xCF, 0xE3, 0xE8)
    d.add_paragraph()
    d.add_paragraph()
    D.taula(["", ""], [
        ["Emplaçament", "C/ Blaise Pascal, 6 – ParcBIT, 07120 Palma (Illes Balears)"],
        ["Promotor", "Universitat de les Illes Balears – Rectorat"],
        ["Expedient de referència", "7/24 – Rectorat UIB"],
        ["Usuaris", "INAGEA · Grup de Biodiversitat · Serveis generals UIB"],
        ["Autor", "Alejandro Marqués Risso"],
        ["Document de partida", "Projecte Bàsic del mateix autor (10-11-2026)"],
        ["Data", DATA],
    ], amples=[4.5, 11.5], size=10)
    t = d.tables[-1]
    t._tbl.remove(t.rows[0]._tr)          # sense capçalera
    for _ in range(4):
        d.add_paragraph()
    p = d.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run("Document 1. Memòria i annexos · Document 2. Plec de condicions · Document 3. Amidaments i "
                  "pressupost · Document 4. Plànols")
    r.font.size = Pt(9)
    r.font.color.rgb = B.ACCENT


def index(D, toc):
    D.h_raw = D.d.add_paragraph()
    p = D.h_raw
    r = p.add_run("Índex")
    r.bold = True
    r.font.size = Pt(17)
    r.font.color.rgb = B.ACCENT
    sec = D.d.sections[-1]
    ample = sec.page_width - sec.left_margin - sec.right_margin
    for lvl, text, pag in toc:
        par = D.d.add_paragraph()
        pf = par.paragraph_format
        pf.left_indent = Cm(0.6 * (lvl - 1))
        pf.space_after = Pt(1 if lvl > 1 else 2)
        pf.space_before = Pt(6 if lvl == 1 else 0)
        pf.tab_stops.add_tab_stop(ample, alignment=2, leader=1)   # dreta, punts
        r = par.add_run(text)
        r.font.size = Pt(10 if lvl == 1 else 9.5 if lvl == 2 else 9)
        r.bold = lvl == 1
        if lvl == 1:
            r.font.color.rgb = B.ACCENT
        r2 = par.add_run("\t" + str(pag))
        r2.font.size = r.font.size
        r2.bold = lvl == 1


def signatura(D):
    D.d.add_paragraph()
    p = D.d.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p.paragraph_format.keep_with_next = True
    p.add_run(DATA).font.size = Pt(10)
    p = D.d.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p.paragraph_format.keep_with_next = True
    if os.path.exists(FIRMA):
        p.add_run().add_picture(FIRMA, width=Cm(4.2))
    p = D.d.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r = p.add_run("Alejandro Marqués Risso\nAutor del projecte")
    r.font.size = Pt(10)


def portadeta(D, num, titol, sub):
    for _ in range(8):
        D.d.add_paragraph()
    p = D.d.add_paragraph()
    D.h(f"Document {num}. {titol}", 1)
    p = D.d.add_paragraph()
    r = p.add_run(sub)
    r.font.size = Pt(11)
    r.italic = True
    r.font.color.rgb = B.GRIS
    D.salt()


def plans(D):
    D.p("Els plànols d'execució es dibuixaran en CAD a partir de la base del Projecte Bàsic. S'hi incorporaran les "
        "cotes, els tipus d'envà i de sostre i els detalls justificats en aquest document. Fins aleshores, les figures 1 i "
        "2 de la memòria fan de referència gràfica per als amidaments.")
    D.taula(["Núm.", "Títol", "Escala", "Contingut principal", "Estat"], [
        ["E-01", "Situació i emplaçament", "1/2000 – 1/500", "Del Projecte Bàsic, sense canvis", "Del PB"],
        ["E-02", "Planta de distribució i cotes", "1/100", "Recintes, superfícies, cotes d'eixos d'envans i portes", "Pendent (CAD)"],
        ["E-03", "Planta de tipus d'envà", "1/100", "T1–T4, juntes de dilatació, reforços, buits B1/B2", "Pendent (CAD)"],
        ["E-04", "Planta de falsos sostres", "1/100", "FT-1/FT-2/FT-3, cota 2,70 m, trampilles, junta del D1", "Pendent (CAD)"],
        ["E-05", "Seccions constructives", "1/50", "Secció per D1–A2 i per S1–pati amb envans, plènum i forjat", "Pendent (CAD)"],
        ["D-01", "Detalls d'envans", "1/5 – 1/10", "Trobades amb solera, forjat, pilar, mur, encreuaments, brancal de porta EI", "Pendent (CAD)"],
        ["D-02", "Detalls de falsos sostres", "1/5 – 1/10", "Penjada, perfil perimetral, FT-3 i junta intumescent, trampilla", "Pendent (CAD)"],
        ["D-03", "Detall del buit al pati", "1/10 – 1/20", "Llinda 2 UPN 120, brancals, ampit i fusteria", "Pendent (CAD)"],
        ["PCI-01", "Protecció contra incendis i evacuació", "1/100", "Sectors, locals de risc, recorreguts, sortides, dotacions", "Pendent (CAD)"],
    ], amples=[1.3, 4.0, 2.0, 6.6, 2.8], size=8, titol="Relació de plànols del Projecte d'Execució")


def construir(toc):
    D = DocTOC("P. Execució · Soterrani R+D+I ParcBIT · A. Marqués Risso")
    portada(D)
    D.seccio_nova("Índex", TITOL_CURT)
    D.titols = []
    index(D, toc)

    D.seccio_nova(TITOL_CURT, "DOCUMENT 1 · MEMÒRIA")
    portadeta(D, 1, "Memòria", "Memòria descriptiva i constructiva, compliment del CTE i annexos")
    g_mem.memoria_descriptiva(D)
    g_mem.memoria_constructiva(D)
    g_mem.cte(D)
    from g_press import resum_global
    files, pem, gg, bi, pbl, iva, total = resum_global()
    g_annex.annexos(D, pem, total)
    signatura(D)

    D.seccio_nova(TITOL_CURT, "DOCUMENT 2 · PLEC DE CONDICIONS")
    portadeta(D, 2, "Plec de condicions", "Condicions facultatives, econòmiques i tècniques particulars")
    g_plec.plec(D)
    signatura(D)

    D.seccio_nova(TITOL_CURT, "DOCUMENT 3 · AMIDAMENTS I PRESSUPOST")
    portadeta(D, 3, "Amidaments i pressupost", "Preus elementals, descompostos, amidaments i resum general")
    g_press.pressupost(D)
    signatura(D)

    D.seccio_nova(TITOL_CURT, "DOCUMENT 4 · PLÀNOLS")
    portadeta(D, 4, "Plànols", "Relació de plànols")
    plans(D)
    return D


def a_pdf(docx):
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", SORTIDA, docx],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return docx[:-5] + ".pdf"


def pagines(pdf, titols):
    n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout).group(1))
    txt = []
    for i in range(1, n + 1):
        t = subprocess.run(["pdftotext", "-f", str(i), "-l", str(i), "-layout", pdf, "-"], capture_output=True, text=True).stdout
        txt.append(re.sub(r"\s+", " ", t))
    out = []
    pg = 2
    while pg < n and "Índex" not in txt[pg - 1]:
        pg += 1
    # saltar les pàgines de l'índex
    while pg < n and txt[pg - 1].count("....") > 3:
        pg += 1
    for lvl, t in titols:
        clau = re.sub(r"\s+", " ", t)[:45]
        j = pg
        while j <= n and clau not in txt[j - 1]:
            j += 1
        if j > n:
            out.append((lvl, t, "–"))
            continue
        pg = j
        out.append((lvl, t, j))
    return out


def main():
    os.makedirs(SORTIDA, exist_ok=True)
    docx = os.path.join(SORTIDA, NOM + ".docx")
    D0 = construir([])
    titols = D0.titols
    D1 = construir([(l, t, "00") for l, t in titols])
    D1.d.save(docx)
    pdf = a_pdf(docx)
    toc = pagines(pdf, titols)
    D2 = construir(toc)
    D2.d.save(docx)
    pdf = a_pdf(docx)
    toc2 = pagines(pdf, titols)
    dif = [(a, b) for a, b in zip(toc, toc2) if a[2] != b[2]]
    print("títols:", len(titols), "sense trobar:", sum(1 for x in toc2 if x[2] == "–"), "diferències:", len(dif))
    print(docx)
    print(pdf)


if __name__ == "__main__":
    main()
