"""Utilitats de maquetació (python-docx) amb la identitat gràfica pròpia del
projecte: Calibri, títols en blau petroli, taules amb capçalera fosca i
files alternes, capçalera i peu de pàgina amb referència del document."""
from docx import Document
from docx.enum.section import WD_ORIENT, WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ACCENT = RGBColor(0x0E, 0x4D, 0x5C)      # blau petroli
ACCENT_HEX = "0E4D5C"
SOFT_HEX = "E6EFF1"
GRIS = RGBColor(0x55, 0x55, 0x55)
FONT = "Calibri"


def fmt(x, d=2):
    """Número amb format català: 1.234,56"""
    if x is None:
        return ""
    s = f"{x:,.{d}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def eur(x):
    return fmt(x) + " €"


def _shade(cell, hexcol):
    tcPr = cell._tc.get_or_add_tcPr()
    sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear")
    sh.set(qn("w:color"), "auto")
    sh.set(qn("w:fill"), hexcol)
    tcPr.append(sh)


def _cell_margins(table, top=40, bottom=40, left=70, right=70):
    tblPr = table._tbl.tblPr
    mar = OxmlElement("w:tblCellMar")
    for k, v in (("top", top), ("left", left), ("bottom", bottom), ("right", right)):
        e = OxmlElement(f"w:{k}")
        e.set(qn("w:w"), str(v))
        e.set(qn("w:type"), "dxa")
        mar.append(e)
    tblPr.append(mar)


def _borders(table, color="9FB6BC", sz=4):
    tblPr = table._tbl.tblPr
    b = OxmlElement("w:tblBorders")
    for k in ("top", "bottom", "insideH"):
        e = OxmlElement(f"w:{k}")
        e.set(qn("w:val"), "single")
        e.set(qn("w:sz"), str(sz))
        e.set(qn("w:color"), color)
        b.append(e)
    for k in ("left", "right", "insideV"):
        e = OxmlElement(f"w:{k}")
        e.set(qn("w:val"), "nil")
        b.append(e)
    tblPr.append(b)


def _repeat_header(row):
    trPr = row._tr.get_or_add_trPr()
    e = OxmlElement("w:tblHeader")
    e.set(qn("w:val"), "true")
    trPr.append(e)


def _no_split(row):
    trPr = row._tr.get_or_add_trPr()
    e = OxmlElement("w:cantSplit")
    e.set(qn("w:val"), "true")
    trPr.append(e)


def field(par, instr, placeholder=""):
    r = par.add_run()
    f1 = OxmlElement("w:fldChar")
    f1.set(qn("w:fldCharType"), "begin")
    r._r.append(f1)
    r2 = par.add_run()
    it = OxmlElement("w:instrText")
    it.set(qn("xml:space"), "preserve")
    it.text = instr
    r2._r.append(it)
    r3 = par.add_run()
    f2 = OxmlElement("w:fldChar")
    f2.set(qn("w:fldCharType"), "separate")
    r3._r.append(f2)
    par.add_run(placeholder)
    r4 = par.add_run()
    f3 = OxmlElement("w:fldChar")
    f3.set(qn("w:fldCharType"), "end")
    r4._r.append(f3)


class Doc:
    def __init__(self, ref):
        self.d = Document()
        self.ref = ref
        self._styles()
        s = self.d.sections[0]
        s.page_width, s.page_height = Cm(21), Cm(29.7)
        s.left_margin = Cm(2.3)
        s.right_margin = Cm(2.0)
        s.top_margin = Cm(2.2)
        s.bottom_margin = Cm(2.0)
        s.header_distance = Cm(1.0)
        s.footer_distance = Cm(1.0)
        self.ntaula = 0
        self.nfig = 0

    # ------------------------------------------------------------ estils
    def _styles(self):
        st = self.d.styles
        n = st["Normal"]
        n.font.name = FONT
        n.font.size = Pt(10.5)
        n.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
        pf = n.paragraph_format
        pf.space_after = Pt(5)
        pf.line_spacing = 1.12
        for lvl, size, before, after in ((1, 17, 6, 10), (2, 13, 14, 5), (3, 11.5, 10, 4), (4, 10.5, 8, 3)):
            h = st[f"Heading {lvl}"]
            h.font.name = FONT
            rf = h.element.rPr.rFonts
            for a in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
                rf.set(qn(a), FONT)
            for a in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
                if rf.get(qn(a)) is not None:
                    del rf.attrib[qn(a)]
            h.font.size = Pt(size)
            h.font.bold = lvl != 4
            h.font.italic = lvl == 4
            h.font.color.rgb = ACCENT if lvl < 4 else GRIS
            h.paragraph_format.space_before = Pt(before)
            h.paragraph_format.space_after = Pt(after)
            h.paragraph_format.keep_with_next = True
        for nom in ("List Bullet", "List Number"):
            s = st[nom]
            s.font.name = FONT
            s.font.size = Pt(10.5)
            s.paragraph_format.space_after = Pt(2)

    # ------------------------------------------------------------ capçaleres
    def capcalera(self, section, esquerra, dreta):
        section.different_first_page_header_footer = False
        h = section.header
        h.is_linked_to_previous = False
        p = h.paragraphs[0]
        p.text = ""
        self._tabs(p, section)
        r = p.add_run(esquerra)
        r.font.size = Pt(8)
        r.font.color.rgb = GRIS
        r = p.add_run("\t" + dreta)
        r.font.size = Pt(8)
        r.font.color.rgb = ACCENT
        r.bold = True
        pPr = p._p.get_or_add_pPr()
        bdr = OxmlElement("w:pBdr")
        b = OxmlElement("w:bottom")
        b.set(qn("w:val"), "single")
        b.set(qn("w:sz"), "6")
        b.set(qn("w:color"), ACCENT_HEX)
        b.set(qn("w:space"), "4")
        bdr.append(b)
        pPr.append(bdr)
        f = section.footer
        f.is_linked_to_previous = False
        p = f.paragraphs[0]
        p.text = ""
        self._tabs(p, section)
        r = p.add_run(self.ref)
        r.font.size = Pt(8)
        r.font.color.rgb = GRIS
        r = p.add_run("\tPàg. ")
        r.font.size = Pt(8)
        field(p, "PAGE", "1")
        for run in p.runs:
            run.font.size = Pt(8)

    @staticmethod
    def _tabs(p, section):
        from docx.enum.text import WD_TAB_ALIGNMENT
        ts = p.paragraph_format.tab_stops
        for pos in (Cm(8.255), Cm(16.51)):
            ts.add_tab_stop(pos, alignment=WD_TAB_ALIGNMENT.CLEAR)
        ts.add_tab_stop(section.page_width - section.left_margin - section.right_margin,
                        alignment=WD_TAB_ALIGNMENT.RIGHT)

    def seccio_nova(self, esquerra, dreta, apaisat=False):
        s = self.d.add_section(WD_SECTION.NEW_PAGE)
        if apaisat:
            s.orientation = WD_ORIENT.LANDSCAPE
            s.page_width, s.page_height = Cm(29.7), Cm(21)
        else:
            s.orientation = WD_ORIENT.PORTRAIT
            s.page_width, s.page_height = Cm(21), Cm(29.7)
        self.capcalera(s, esquerra, dreta)
        return s

    # ------------------------------------------------------------ text
    def h(self, text, lvl=1):
        return self.d.add_heading(text, lvl)

    def p(self, text="", bold_lead=None, italic=False, size=None, align=None, color=None, after=None):
        par = self.d.add_paragraph()
        if bold_lead:
            r = par.add_run(bold_lead + " ")
            r.bold = True
        self._rich(par, text, italic=italic, size=size, color=color)
        if align == "c":
            par.alignment = WD_ALIGN_PARAGRAPH.CENTER
        elif align == "r":
            par.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        else:
            par.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        if after is not None:
            par.paragraph_format.space_after = Pt(after)
        return par

    def _rich(self, par, text, italic=False, size=None, color=None):
        """Admet **negreta** dins el text."""
        parts = text.split("**")
        for i, t in enumerate(parts):
            if not t:
                continue
            r = par.add_run(t)
            r.bold = i % 2 == 1
            r.italic = italic
            if size:
                r.font.size = Pt(size)
            if color:
                r.font.color.rgb = color

    def ll(self, items, num=False):
        for i, it in enumerate(items, 1):
            if num:
                par = self.d.add_paragraph()
                par.paragraph_format.left_indent = Cm(0.75)
                par.paragraph_format.first_line_indent = Cm(-0.5)
                par.paragraph_format.space_after = Pt(2)
                r = par.add_run(f"{i}.\t")
                r.bold = True
                r.font.color.rgb = ACCENT
                par.paragraph_format.tab_stops.add_tab_stop(Cm(0.75))
            else:
                par = self.d.add_paragraph(style="List Bullet")
            if isinstance(it, tuple):
                r = par.add_run(it[0] + " ")
                r.bold = True
                self._rich(par, it[1])
            else:
                self._rich(par, it)
            par.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    def nota(self, text):
        t = self.d.add_table(rows=1, cols=1)
        self._amples(t, [16.5])
        c = t.cell(0, 0)
        _shade(c, SOFT_HEX)
        _cell_margins(t, 90, 90, 140, 140)
        par = c.paragraphs[0]
        self._rich(par, text, size=9.5)
        par.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        tblPr = t._tbl.tblPr
        b = OxmlElement("w:tblBorders")
        e = OxmlElement("w:left")
        e.set(qn("w:val"), "single")
        e.set(qn("w:sz"), "24")
        e.set(qn("w:color"), ACCENT_HEX)
        b.append(e)
        tblPr.append(b)
        self.d.add_paragraph().paragraph_format.space_after = Pt(2)

    def salt(self):
        self.d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

    # ------------------------------------------------------------ taules
    def taula(self, capc, files, amples=None, titol=None, alinea=None, size=8.5, total=None, negretes=()):
        """capc: llista de capçaleres; files: llista de llistes (str o números);
        alinea: cadena amb 'l','r','c' per columna; total: fila final destacada."""
        if titol:
            self.ntaula += 1
            cp = self.d.add_paragraph()
            r = cp.add_run(f"Taula {self.ntaula}. ")
            r.bold = True
            r.font.size = Pt(9)
            r.font.color.rgb = ACCENT
            r = cp.add_run(titol)
            r.font.size = Pt(9)
            r.font.color.rgb = ACCENT
            cp.paragraph_format.keep_with_next = True
            cp.paragraph_format.space_after = Pt(3)
        nc = len(capc)
        t = self.d.add_table(rows=1, cols=nc)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        t.autofit = False
        _borders(t)
        _cell_margins(t)
        al = alinea or ("l" * nc)
        amap = {"l": WD_ALIGN_PARAGRAPH.LEFT, "r": WD_ALIGN_PARAGRAPH.RIGHT, "c": WD_ALIGN_PARAGRAPH.CENTER}
        for j, c in enumerate(capc):
            cell = t.rows[0].cells[j]
            _shade(cell, ACCENT_HEX)
            par = cell.paragraphs[0]
            r = par.add_run(c)
            r.bold = True
            r.font.size = Pt(size)
            r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
            par.alignment = amap.get(al[j], WD_ALIGN_PARAGRAPH.LEFT) if al[j] != "l" else WD_ALIGN_PARAGRAPH.LEFT
        _repeat_header(t.rows[0])
        allrows = list(files) + ([total] if total else [])
        for i, f in enumerate(allrows):
            row = t.add_row()
            _no_split(row)
            es_total = total is not None and i == len(allrows) - 1
            for j, v in enumerate(f):
                cell = row.cells[j]
                if es_total:
                    _shade(cell, "CFDFE3")
                elif i % 2 == 1:
                    _shade(cell, "F3F7F8")
                par = cell.paragraphs[0]
                par.paragraph_format.space_after = Pt(0)
                txt = v if isinstance(v, str) else fmt(v)
                self._rich(par, txt, size=size)
                if es_total or i in negretes:
                    for r in par.runs:
                        r.bold = True
                par.alignment = amap[al[j]]
        if amples:
            self._amples(t, amples)
        sp = self.d.add_paragraph()
        sp.paragraph_format.space_after = Pt(3)
        return t

    def _amples(self, t, amples):
        tblPr = t._tbl.tblPr
        tw = OxmlElement("w:tblW")
        tw.set(qn("w:w"), str(int(sum(amples) * 567)))
        tw.set(qn("w:type"), "dxa")
        for e in tblPr.findall(qn("w:tblW")):
            tblPr.remove(e)
        tblPr.append(tw)
        lay = OxmlElement("w:tblLayout")
        lay.set(qn("w:type"), "fixed")
        tblPr.append(lay)
        grid = t._tbl.tblGrid
        for j, gc in enumerate(grid.findall(qn("w:gridCol"))):
            gc.set(qn("w:w"), str(int(amples[j] * 567)))
        for row in t.rows:
            for j, w in enumerate(amples):
                row.cells[j].width = Cm(w)

    def figura(self, ruta, ample_cm, peu):
        self.nfig += 1
        par = self.d.add_paragraph()
        par.alignment = WD_ALIGN_PARAGRAPH.CENTER
        par.add_run().add_picture(ruta, width=Cm(ample_cm))
        par.paragraph_format.keep_with_next = True
        cp = self.d.add_paragraph()
        cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = cp.add_run(f"Figura {self.nfig}. ")
        r.bold = True
        r.font.size = Pt(9)
        r.font.color.rgb = ACCENT
        r = cp.add_run(peu)
        r.font.size = Pt(9)
        r.font.color.rgb = GRIS

    def index(self):
        par = self.d.add_paragraph()
        field(par, 'TOC \\o "1-3" \\h \\z \\u', "Actualitzeu l'índex (clic dret → Actualitza el camp).")

    def save(self, ruta):
        # forçar l'actualització de camps en obrir el document a Word
        st = self.d.settings.element
        u = OxmlElement("w:updateFields")
        u.set(qn("w:val"), "true")
        st.append(u)
        self.d.save(ruta)
