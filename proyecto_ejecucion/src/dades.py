"""Càlcul únic de totes les dades numèriques del projecte (en memòria cau)."""
from functools import lru_cache
import geometria as G
import calculos as C
import pressupost as PR

H = PR.H          # altura de disseny i amidament (3,85 m)


@lru_cache(None)
def tot():
    rec = G.recintos()
    oc = C.ocupacio()
    rc = C.recorreguts()
    bloq = {s: C.recorreguts(excloure=s) for s in G.SALIDAS}
    R = {}
    for c, (u, a) in rec.items():
        R[c] = dict(nom=G.RECINTOS[c][0], usuari=G.RECINTOS[c][1], us=G.RECINTOS[c][3],
                    ft=G.RECINTOS[c][4], util=u.area, cons=C.sup_construida(c),
                    v385=C.volum(c, H), v390=C.volum(c, 3.90), oc=oc.get(c, 0),
                    rec=rc[c]["sortida"], alt=rc[c]["alternatiu"],
                    bloq=max(bloq[s][c]["sortida"] for s in G.SALIDAS))
    return dict(R=R, int_A1=C.recorregut_interior("A1", "P12"), int_A2=C.recorregut_interior("A2", "P17"),
                lt=G.longitud_tabiques(), amid=PR.amidaments(), press=PR.pressupost(),
                util=sum(r["util"] for r in R.values()), ambit=G.ambito().area)
