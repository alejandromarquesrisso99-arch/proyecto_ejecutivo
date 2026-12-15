"""Capítol 5: Plec de condicions."""
import pressupost as PR
from docbase import fmt


def plec(D):
    D.h("5. Plec de condicions", 1)
    D.p("Aquest plec regula l'execució de les obres juntament amb la memòria, els plànols i el pressupost. "
        "Si hi ha contradiccions entre documents, preval el que hagi aclarit per escrit la direcció facultativa. Si no hi "
        "ha cap aclariment, l'ordre de prevalença és aquest: plec, plànols, memòria i pressupost. Com que el promotor és "
        "una administració pública, el contracte es regeix per la Llei 9/2017 (LCSP) i pel plec de clàusules "
        "administratives particulars de la licitació. Les condicions que segueixen el complementen en els aspectes "
        "tècnics i de relació entre els agents (Llei 38/1999, LOE).")

    # ================================================================== I
    D.h("5.1 Condicions facultatives", 2)
    D.h("5.1.1 Obligacions i drets del contractista", 3)
    D.ll(["Executar l'obra d'acord amb el projecte, la normativa vigent i les instruccions de la direcció facultativa, "
          "amb la qualitat exigida.",
          "Designar un cap d'obra amb titulació tècnica i experiència suficients, que estigui present a l'obra durant la "
          "jornada i tingui capacitat per rebre ordres en nom del contractista.",
          "Abans de començar, rebre del promotor l'Estudi de Seguretat i Salut, redactar-ne el Pla de Seguretat i Salut i "
          "sotmetre'l a l'aprovació del coordinador.",
          "Tenir a l'oficina d'obra el projecte complet, el llibre d'ordres i assistències, el llibre d'incidències, el "
          "Pla de Seguretat i Salut i la documentació de control de qualitat.",
          "Signar l'acta de replanteig i l'acta de recepció, facilitar les dades per a la documentació de l'obra "
          "executada i constituir les garanties de l'article 19 de la LOE que li corresponguin.",
          "Formalitzar les subcontractacions dins dels límits de l'article 215 de la LCSP i de la Llei 32/2006 "
          "reguladora de la subcontractació al sector de la construcció.",
          "Executar els treballs que, sense ser al projecte, siguin necessaris per a la bona construcció i ho ordeni la "
          "direcció facultativa, sempre dins els límits de modificació del contracte."])
    D.p("El contractista pot presentar per escrit reclamacions sobre les ordres de la direcció facultativa al "
        "responsable del contracte. Si són de caràcter econòmic, es resolen segons l'apartat 5.2.")

    D.h("5.1.2 Seguretat i salut i responsabilitats", 3)
    D.p("El contractista i els subcontractistes han d'aplicar els principis de l'acció preventiva (art. 15 de la Llei "
        "31/1995), complir i fer complir el Pla de Seguretat i Salut, informar els treballadors autònoms i atendre les "
        "instruccions del coordinador en matèria de seguretat i salut durant l'execució (art. 11 del RD 1627/1997). "
        "Responen solidàriament de les mesures del pla que els afectin. Pel que fa a la LOE (art. 17.6), el constructor "
        "respon directament dels danys materials causats per impericia, per falta de capacitat o per deficiències dels "
        "productes que hagi aportat.")
    D.p("L'obra es fa en un edifici en ús. El contractista ha de mantenir sempre lliure el recorregut general d'evacuació "
        "que travessa l'àmbit, separar físicament la zona d'obra, coordinar els talls d'instal·lacions amb el Servei "
        "d'Infraestructures de la UIB i limitar els treballs amb soroll a l'horari que s'acordi.")

    D.h("5.1.3 Prescripcions generals sobre treballs, materials i mitjans auxiliars", 3)
    D.ll([("Inici i ritme:", "els treballs comencen a partir de l'acta de replanteig, amb avís previ de 48 h a la "
                             "direcció facultativa, i segueixen el programa de treball aprovat."),
          ("Ordre dels treballs:", "el fixa el contractista, llevat que per raons tècniques la direcció facultativa en "
                                   "disposi un altre. Als capítols 04 i 05 s'han de respectar els punts d'aturada del pla "
                                   "de control (annex 2)."),
          ("Obres ocultes:", "abans de tancar envans i falsos sostres, s'han d'aixecar plànols i fer un reportatge "
                             "fotogràfic de les instal·lacions, els reforços i els segellats que quedin ocults. La direcció "
                             "d'execució els ha de signar."),
          ("Treballs defectuosos:", "la direcció facultativa pot ordenar refer els treballs que no compleixin el "
                                    "projecte, a càrrec del contractista. Si hi ha sospita de vicis ocults, pot ordenar "
                                    "assaigs o destruccions parcials, que paga el contractista si es confirma el defecte."),
          ("Materials:", "no es poden fer servir abans que la direcció d'execució els hagi acceptat. S'han d'aportar la "
                         "declaració de prestacions, el marcatge CE i, en els sistemes resistents al foc, l'informe de "
                         "classificació vigent."),
          ("Mitjans auxiliars:", "bastides, plataformes, elevadors de plaques i proteccions són responsabilitat del "
                                 "contractista i s'inclouen al preu de les unitats (costos directes complementaris).")])

    D.h("5.1.4 Recepció de l'obra", 3)
    D.p("Quan l'obra estigui acabada es fa la recepció, d'acord amb l'article 243 de la LCSP i l'article 6 de la LOE. "
        "L'acta ha de recollir les parts, la data del certificat final d'obra, el cost final, les reserves si n'hi ha i "
        "el termini per esmenar-les. A partir de la recepció comencen el termini de garantia contractual (un any, si "
        "el plec administratiu no en fixa un altre) i els terminis de responsabilitat de l'article 17 de la LOE (un, "
        "tres i deu anys). Abans de la recepció s'ha de fer l'amidament general de l'obra executada i s'ha de lliurar "
        "la documentació de l'obra executada, que s'incorpora al Llibre de l'Edifici.")

    D.h("5.1.5 Direcció facultativa", 3)
    D.p("**Director d'obra.** Dirigeix el desenvolupament de l'obra en els aspectes tècnics, estètics, urbanístics i "
        "mediambientals. Resol les contingències, dona instruccions mitjançant el llibre d'ordres, elabora les "
        "modificacions necessàries amb la conformitat del promotor i subscriu el certificat final d'obra (art. 12 LOE).")
    D.p("**Director d'execució.** Dirigeix l'execució material i en controla la qualitat i la quantitat. Verifica la "
        "recepció dels productes, ordena els assaigs, comprova replanteigs i execució, subscriu les certificacions i "
        "recull els resultats del control per a la documentació final (art. 13 LOE). En aquest projecte li corresponen "
        "els punts d'aturada de l'annex 2.")

    # ================================================================== II
    D.h("5.2 Condicions econòmiques", 2)
    D.ll([("Preus:", "els preus unitaris del capítol 6 inclouen materials, mà d'obra, mitjans auxiliars (costos directes "
                     "complementaris, 2 %) i costos indirectes (3 %), segons l'art. 130 del RGLCAP. Sobre el pressupost "
                     "d'execució material s'hi apliquen un 13 % de despeses generals, un 6 % de benefici industrial i "
                     "l'IVA vigent."),
          ("Preus contradictoris:", "si cal una unitat no prevista, es fixa el preu contradictori a partir dels preus "
                                    "elementals del capítol 6 i segons el procediment de l'art. 242 de la LCSP."),
          ("Amidament i abonament:", "s'abona l'obra realment executada, amidada amb els criteris del plec tècnic "
                                     "(apartat 5.3). No s'abonen els excessos que no hagi ordenat la direcció facultativa."),
          ("Certificacions:", "són mensuals i tenen la consideració de pagaments a compte (art. 240 LCSP)."),
          ("Revisió de preus:", "no s'aplica, perquè la durada prevista (4 mesos) és inferior als dos anys de l'art. 103 "
                                "de la LCSP."),
          ("Garanties i penalitats:", "garantia definitiva del 5 % del preu d'adjudicació (art. 107 LCSP) i penalitats "
                                      "per demora segons l'art. 193 de la LCSP i el plec administratiu."),
          ("Liquidació:", "dins el termini legal posterior a la recepció i un cop acabat el termini de garantia, amb "
                          "l'informe favorable del director d'obra sobre l'estat de l'obra.")])

    # ================================================================== III
    D.h("5.3 Condicions tècniques particulars", 2)
    D.h("5.3.1 Condicions generals dels productes", 3)
    D.p("Tots els productes tindran el marcatge CE i la declaració de prestacions segons el Reglament (UE) 305/2011, amb "
        "les prestacions mínimes indicades a la memòria constructiva (taula de materials). Les plaques, perfils, pastes i "
        "accessoris de cada sistema seran del mateix fabricant, o bé d'una combinació que el fabricant del sistema "
        "accepti expressament i que coincideixi amb la dels assaigs de foc. Es poden proposar productes equivalents als "
        "de referència si s'acrediten prestacions iguals o millors i la direcció facultativa ho aprova. Les marques "
        "comercials esmentades al projecte són només referències de qualitat.")

    D.h("5.3.2 Unitats d'obra", 3)
    plecs = {
        "04.01": dict(
            norma="UNE 102043; UNE-EN 520; UNE-EN 14195; UNE-EN 13162; UNE-EN 13963; CTE DB-SI.",
            previ="Àmbit tancat i sec, solera acabada i neta, instal·lacions soterrades provades, replanteig aprovat.",
            exec="Replanteig, fixació de canals amb banda estanca (ancoratges ≤ 60 cm), muntants @400 mm i doble muntant "
                 "a brancals, primera cara (2 capes a trencajunt), instal·lacions i reforços, llana mineral, inspecció, "
                 "segona cara, juntes i cantoneres Q2. Junta de dilatació en trams de més de 15 m.",
            verif="Toleràncies de l'apartat 2.2.9 de la memòria; inspecció de la cambra abans de tancar.",
            amid="Superfície a eixos entre cares de pilars o murs, per l'altura de solera a forjat. No es dedueixen buits "
                 "≤ 4 m², perquè es compensen amb la formació de brancals i llindes. Els buits de més de 4 m² es dedueixen "
                 "en la part que excedeixi els 4 m²."),
        "04.02": dict(norma="Ídem 04.01.", previ="Ídem 04.01.",
                      exec="Com 04.01. La placa H1 es col·loca sempre cap al recinte humit i les juntes d'aquesta cara "
                           "es tracten amb pasta hidròfuga. Separació de 15 mm amb el paviment i segellat elàstic.",
                      verif="Ídem 04.01. A més, cal comprovar l'orientació de les plaques H1 abans del tractament de juntes.",
                      amid="Ídem 04.01."),
        "04.03": dict(norma="Ídem 04.01 i UNE-EN 13501-2; UNE-EN 1364-1.",
                      previ="Ídem 04.01. Cal disposar de l'informe de classificació EI 120 del sistema abans de la comanda.",
                      exec="Com 04.01, amb les plaques DF, la llana i la separació de perfils de l'assaig. Juntes amb "
                           "pasta per a sistemes resistents al foc. Coronació amb junta de 10 mm farcida de llana de roca. "
                           "No s'admeten caixes de mecanismes sense protecció assajada.",
                      verif="Correspondència amb l'informe d'assaig en cada recinte (punt d'aturada) i reportatge fotogràfic.",
                      amid="Ídem 04.01."),
        "04.04": dict(norma="UNE 102043; UNE-EN 520; UNE-EN 14195; UNE-EN 13501-2.",
                      previ="Mur existent sec i sanejat. Instal·lacions del mur retirades o protegides.",
                      exec="Canals amb banda estanca, muntants @400 separats 10 mm del mur i sense contacte amb ell, "
                           "dues plaques DF a trencajunt i juntes per a sistemes resistents al foc. Trobades amb "
                           "envans T3 segellades.",
                      verif="Desplom ≤ 5 mm i planor ≤ 3 mm/2 m; correspondència amb l'assaig.",
                      amid="Superfície de parament trasdossat a cara interior, per l'altura de solera a forjat, "
                           "sense deduir buits ≤ 4 m²."),
        "04.05": dict(norma="UNE-EN 1366-4; UNE-EN 13501-2.", previ="Envà acabat; junta neta i seca.",
                      exec="Farciment amb llana de roca comprimida en tota la fondària i aplicació de massilla "
                           "intumescent per les dues cares, amb el gruix i la profunditat que indica el fabricant.",
                      verif="Continuïtat i gruix del segellat; etiquetatge de la junta.",
                      amid="Longitud de junta realment segellada (coronacions i trobades verticals)."),
        "04.06": dict(norma="UNE-EN 1366-3; UNE-EN 13501-2.", previ="Cables estesos i fixats.",
                      exec="Segons el DEE del sistema: tall net del buit, nòduls de llana de roca i massilla intumescent a "
                           "les dues cares. Identificació amb etiqueta.",
                      verif="Correspondència amb el DEE i el registre de passos.", amid="Unitat de pas executada."),
        "04.07": dict(norma="UNE-EN 1366-3; UNE-EN 13501-2.", previ="Canonada instal·lada i provada.",
                      exec="Col·locació de collarí intumescent a cada cara de l'element, fixat amb tacs metàl·lics, i "
                           "segellat de la junta perimetral.",
                      verif="Diàmetre del collarí adequat al tub; fixació.", amid="Unitat de pas executada."),
        "04.08": dict(norma="CTE DB-SE-A; Codi Estructural (acer); UNE-EN 10025.",
                      previ="Cales de comprovació del mur, apuntalament, zona abalisada i protecció de l'entorn.",
                      exec="Segons l'apartat 2.2.7 de la memòria: llinda prèvia de 2 UPN 120 amb platines, rebuda amb "
                           "morter M-10, tall amb disc, enderroc manual, massissat de brancals i ampit, i retirada de la runa.",
                      verif="Recolzament ≥ 0,20 m, horitzontalitat, absència de fissures després de desapuntalar.",
                      amid="Unitat de buit executada, amb llinda, brancals i retirada de runa inclosos."),
        "04.09": dict(norma="—", previ="Envà amb la primera cara acabada.",
                      exec="Obertura amb serra de calar, col·locació del marc i de la tapa enrasada.",
                      verif="Funcionament i enrasament.", amid="Unitat col·locada."),
        "05.01": dict(norma="UNE 102043; UNE-EN 520; UNE-EN 14195; UNE-EN 13964.",
                      previ="Envans amb la primera mà de pasta, instal·lacions del plènum provades, recinte tancat i sec.",
                      exec="Perfil perimetral a 2,70 m, penjades cada 1,0 m amb ancoratge metàl·lic i vareta, F-530 "
                           "@500 mm nivellats, placa cargolada perpendicular als perfils, juntes Q2 i forats per a "
                           "mecanismes. Junta de dilatació al D1.",
                      verif="Planor ± 2 mm/2 m; penjades; reportatge del plènum abans de tancar.",
                      amid="Superfície en projecció horitzontal entre paraments, sense deduir buits de lluminàries ni de registres."),
        "05.02": dict(norma="Ídem 05.01.", previ="Ídem 05.01.",
                      exec="Com 05.01 amb placa H1 i pasta hidròfuga.", verif="Ídem 05.01.", amid="Ídem 05.01."),
        "05.03": dict(norma="Ídem 05.01 i UNE-EN 1364-2; UNE-EN 13501-2.",
                      previ="Ídem 05.01. Instal·lacions d'A2 i V1 situades per sota de la cota del sostre o amb sistema "
                            "assajat. Informe de classificació EI 120 disponible.",
                      exec="Segons l'assaig de referència: F-530 @400 mm, penjades cada 0,8 m amb ancoratge metàl·lic, "
                           "2 plaques DF a trencajunt, segellat intumescent perimetral i juntes per a sistemes "
                           "resistents al foc. Sense registres ni encastats.",
                      verif="Correspondència amb l'informe d'assaig (punt d'aturada); reportatge fotogràfic.",
                      amid="Ídem 05.01."),
        "05.04": dict(norma="—", previ="Fals sostre col·locat.",
                      exec="Obertura amb serra, reforç perimetral amb perfil, marc i tapa enrasats.",
                      verif="Obertura i tancament correctes.", amid="Unitat col·locada."),
    }
    for cod, p in PR.P.items():
        D.h(f"{cod} {p['curt']} ({p['ut']})", 4)
        D.p(p["llarg"], size=9.5)
        x = plecs[cod]
        D.taula(["Aspecte", "Condició"], [
            ["Normativa", x["norma"]], ["Condicions prèvies", x["previ"]], ["Execució", x["exec"]],
            ["Comprovació", x["verif"]], ["Amidament i abonament", x["amid"]],
            ["Conservació fins a la recepció", "Protecció contra cops i humitat. Les reparacions van a càrrec del "
                                               "contractista fins a la recepció."],
        ], amples=[3.6, 13.1], size=8)
