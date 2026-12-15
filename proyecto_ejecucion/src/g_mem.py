"""Document 1: Memòria (descriptiva, constructiva i compliment del CTE)."""
import math
import geometria as G
import pressupost as PR
from docbase import fmt, eur
from dades import tot, H

FIG = "../figuras/"


def f1(x):
    return fmt(x, 1)


# ====================================================================== 1
def memoria_descriptiva(D):
    d = tot()
    R = d["R"]
    D.h("1. Memòria descriptiva", 1)

    D.h("1.1 Agents", 2)
    D.taula(["Agent", "Identificació"], [
        ["Promotor", "Universitat de les Illes Balears (UIB) – Rectorat. Ctra. de Valldemossa, km 7,5. 07122 Palma"],
        ["Autor del projecte", "Alejandro Marqués Risso, estudiant de l'assignatura 22425 Projectes Industrials (UIB). "
                               "Exercici acadèmic sobre l'Expedient 7/24"],
        ["Document de partida", "Projecte Bàsic redactat pel mateix autor (Palma, 10 de novembre de 2026) i Estudi Tècnic "
                                "Preliminar del Servei Tècnic i d'Infraestructures de la UIB"],
        ["Direcció d'obra, direcció d'execució, coordinació de SiS i laboratori de control",
         "A designar pel promotor abans de l'acta de replanteig (Llei 38/1999, LOE, i Llei 9/2017, LCSP)"],
    ], amples=[5, 11.7], titol="Agents que intervenen en el projecte")

    D.h("1.2 Objecte i abast del Projecte d'Execució", 2)
    D.p("Aquest document és el Projecte d'Execució de la reforma parcial de la planta soterrani del Complex Balear "
        "d'R+D+I del ParcBIT (C/ Blaise Pascal, 6 – 07120 Palma), on s'habiliten laboratoris i magatzems per a l'Institut "
        "d'Investigacions Agroambientals i d'Economia de l'Aigua (INAGEA), per al Grup de Biodiversitat i per a serveis "
        "generals de la UIB. Desenvolupa el Projecte Bàsic aprovat en la fase anterior de l'assignatura fins al nivell de "
        "definició que exigeix l'Annex I de la Part I del CTE per a la fase d'execució.")
    D.p("D'acord amb la guia de la pràctica, en aquesta fase es desenvolupen de manera completa els sistemes següents:")
    D.ll([("Fàbriques i envans:", "especificació de materials i sistemes, requisits d'execució i justificació mecànica, "
                                  "acústica i de resistència al foc, considerant una altura lliure del local inferior a 3,90 m."),
          ("Falsos sostres:", "definició dels sistemes, amb atenció especial al magatzem d'etanol, i instruccions "
                              "d'execució i de manteniment bàsic."),
          ("Pressupost:", "preus descompostos (materials, mà d'obra i costos auxiliars) i amidament real dels dos capítols."),
          ("Compliment del CTE:", "justificació completa del DB-SI; la resta de documents bàsics es relacionen amb "
                                  "l'abast que tenen en aquesta reforma."),
          ("Plànols de detall:", "es lliuraran en format CAD en una entrega posterior (vegeu el Document 4).")])
    D.p("La resta de capítols (paviments, fusteria, revestiments i instal·lacions) mantenen la definició i la valoració del "
        "Projecte Bàsic, que s'integren en el resum general del pressupost perquè l'import global de l'obra sigui coherent.")

    D.h("1.3 Informació prèvia", 2)
    D.p("Les dades d'emplaçament, la normativa urbanística i l'estat actual es van descriure al Projecte Bàsic i no "
        "varien. Se'n recull un resum per facilitar la lectura d'aquest document.")
    D.taula(["Concepte", "Dada"], [
        ["Emplaçament", "C/ Blaise Pascal, 6 – ParcBIT, 07120 Palma. Ref. cadastral 8676340DD6887F"],
        ["Planejament", "PGOU de Palma i Pla Especial del ParcBIT (MP núm. 4). Zona A – Terciari"],
        ["Edifici", "PS + PB + 2 plantes; 10.142 m² construïts (soterrani 2.677 m²)"],
        ["Àmbit de la reforma", f"Franja diàfana del soterrani: {fmt(502.40)} m² útils / {fmt(526.27)} m² construïts"],
        ["Estructura existent", "Pilars i forjat de formigó armat; murs de bloc de formigó cap al pati i l'aparcament"],
        ["Altura lliure sòl–forjat", f"Inferior a 3,90 m (guia de la pràctica). Es projecta amb {fmt(H)} m i es "
                                     "comprova la classificació de riscos amb 3,90 m"],
        ["Comunicacions", "Nucli d'escala protegida i ascensor, pati interior i aparcament (sector independent)"],
    ], amples=[4.5, 12.2], titol="Resum de les dades de partida")

    D.h("1.4 Descripció de la solució", 2)
    D.p("Es manté l'organització del Projecte Bàsic: un distribuïdor comú en «T» (D1) que uneix les tres sortides "
        "existents (escala protegida, pati i aparcament) i reparteix l'àmbit en tres zones. A l'ala oest hi ha els "
        "laboratoris i magatzems de l'INAGEA, servits pel distribuïdor propi D2; a l'ala est, el laboratori i les dues sales "
        "de col·leccions del Grup de Biodiversitat, amb el magatzem d'etanol A2 a l'extrem, accessible només a través "
        "del vestíbul d'independència V1; i a la franja sud, quatre magatzems generals de la UIB.")
    D.p("Tota la compartimentació es resol amb envans secs de plaques de guix laminat (PGL) que arriben fins a la cara "
        "inferior del forjat. Per sota s'hi disposa un fals sostre continu a 2,70 m d'altura, que deixa un plènum per a les "
        "instal·lacions. La figura 1 mostra els tipus d'envà sobre la planta i la figura 2, els tipus de fals sostre.")
    D.figura(FIG + "esquema_envans.png", 16.5, "Esquema de la planta reformada amb els tipus d'envà (T1 a T4), les "
                                              "portes i els buits nous al pati. Font: elaboració pròpia a partir del "
                                              "plànol 03 del Projecte Bàsic.")

    D.h("1.4.1 Quadre de superfícies i volums", 3)
    files = []
    for c, r in R.items():
        files.append([c, r["nom"], r["usuari"], r["util"], r["cons"], f1(r["v385"]), f1(r["v390"])])
    tu = sum(r["util"] for r in R.values())
    tc = sum(r["cons"] for r in R.values())
    D.taula(["Codi", "Recinte", "Usuari", "S. útil (m²)", "S. constr. (m²)", f"V a {fmt(H)} m (m³)", "V a 3,90 m (m³)"],
            files, amples=[1.2, 5.6, 2.2, 1.9, 2.0, 1.9, 1.9], alinea="lllrrrr",
            total=["", "Total", "", tu, tc, "", ""],
            titol="Superfícies útils, construïdes i volums de cada recinte (amidament sobre el model de la planta)")
    D.p(f"La superfície construïda de cada recinte s'obté a eixos dels envans, afegint-hi el semigruix dels murs de "
        f"l'àmbit; és la que s'utilitza per calcular el volum construït que demana la taula 2.1 del DB-SI. La suma de "
        f"superfícies útils ({fmt(tu)} m²) és pràcticament igual a la del Projecte Bàsic ({fmt(484.56)} m²): els dos "
        f"desplaçaments d'envà de l'apartat 1.5 només redistribueixen superfície entre recintes veïns.")

    D.h("1.5 Modificacions respecte del Projecte Bàsic", 2)
    D.p("En passar al nivell d'execució s'han revisat els càlculs i les solucions del Projecte Bàsic. La distribució i "
        "els criteris de disseny es mantenen, però hi ha canvis puntuals. Tots responen a una causa tècnica concreta i "
        "es recullen a la taula següent.")
    r = R
    D.taula(["Núm.", "Aspecte", "Projecte Bàsic", "Projecte d'Execució", "Motiu"], [
        ["1", "Altura per al volum dels locals (DB-SI, taula 2.1)", "2,70 m (cota del fals sostre)",
         f"Altura fins al forjat: {fmt(H)} m de disseny i comprovació amb 3,90 m",
         "Els envans arriben al forjat i el plènum forma part del volum del recinte. La guia fixa una altura inferior a 3,90 m."],
        ["2", "Envà A1 | S9", "y = 14,60 m", "y = 13,80 m (desplaçat 0,80 m cap al D1)",
         f"Amb l'altura real, A1 tenia uns 220 m³ (risc mitjà). Ara té {f1(r['A1']['v390'])} m³ a 3,90 m: es manté en risc baix "
         f"(≤ 200 m³), com preveia el Bàsic. S9 passa de 29,41 a {fmt(r['S9']['util'])} m²."],
        ["3", "Envà S4 | S5", "x = 9,15 m", "x = 9,45 m",
         f"S5 quedava per sobre de 100 m³ i hauria estat local de risc especial. Ara té {f1(r['S5']['v390'])} m³ a 3,90 m."],
        ["4", "Classificació del magatzem A2", "Risc baix pel volum (186,6 m³), projectat com a risc mitjà",
         f"Risc mitjà pel volum: {f1(r['A2']['v390'])} m³ (200 < V ≤ 400)",
         "Les condicions de risc mitjà ja previstes al Bàsic passen a ser obligatòries; no hi ha cap canvi de solució."],
        ["5", "Trasdossat del magatzem A2", "Trasdossat de 0,10 m", "Trasdossat autoportant M70 + 2 PPF 15 (0,11 m)",
         "Amb muntants de 48 mm no s'arriba a 3,85 m d'altura. Cal el perfil de 70 mm."],
        ["6", "Porta P16 (vestíbul de l'ascensor → V1)", "EI2 30-C5", "EI2 60-C5",
         "Obre al vestíbul del nucli de l'escala protegida. S'hi aplica la resistència dels accessos a l'escala "
         "(DB-SI, annex A)."],
        ["7", "Muntants dels envans", "Sense especificar", "Separació de 400 mm i doble muntant als brancals",
         f"Altura de {fmt(H)} m (≤ 4,25 m del fabricant amb muntants a 400 mm)."],
        ["8", "Registres del fals sostre", "Fals sostre continu amb registres a tota la planta",
         "Sense registres a A2 i V1 (FT-3). Les instal·lacions d'A2 van per sota del fals sostre",
         "Un registre trencaria la resistència EI 120 assajada del sostre."],
        ["9", "Altura d'evacuació", "3,70 m", f"≈ {fmt(H + 0.30)} m ({fmt(H)} m lliures + cantell del forjat)",
         "Continua dins l'interval 2,80 < h ≤ 6,00 m. Les conclusions del SI 3 no canvien."],
        ["10", "Ocupació de càlcul", "32 persones", f"{sum(x['oc'] for x in R.values())} persones",
         "Per l'augment de superfície del laboratori S9 (canvi 2)."],
        ["11", "Pressupost dels capítols 04 i 05", "Estimació per percentatge del PEM",
         "Amidament real i preus descompostos", "Exigència de la fase d'execució (vegeu el Document 3)."],
    ], amples=[1.0, 3.0, 3.1, 4.0, 5.6], alinea="clllll", size=8, titol="Canvis introduïts respecte del Projecte Bàsic")

    D.h("1.6 Prestacions de l'edifici", 2)
    D.p("Les prestacions per requisit bàsic de la LOE són les del Projecte Bàsic. En aquest document només es concreten "
        "les que depenen dels sistemes desenvolupats:")
    D.taula(["Requisit", "Prestació dels envans i falsos sostres"], [
        ["Seguretat estructural", "Els envans són autoportants, recolzen sobre la solera i no carreguen el forjat. El fals "
                                  "sostre penja del forjat amb una càrrega ≤ 0,35 kN/m². Les llindes dels buits al pati es "
                                  "calculen a l'apartat 2.2.7."],
        ["Seguretat en cas d'incendi", "Envans EI 90 a tota la planta i EI 120 als vestíbuls i al magatzem d'etanol. Fals "
                                       "sostre EI 120 a A2 i V1. Reacció al foc A2-s1,d0 a parets i sostres."],
        ["Seguretat d'utilització", "Superfícies llises i sense arestes vives (cantoneres metàl·liques). Cap element "
                                    "penjat per sota de 2,20 m als recorreguts."],
        ["Salubritat", "Placa H1 hidròfuga al laboratori humit S1 (envans i sostre). Superfícies rentables."],
        ["Protecció davant el soroll", "Envans amb RA ≈ 55 dBA (catàleg del fabricant), tot i que el DB-HR no s'aplica a "
                                       "aquesta reforma."],
        ["Funcionalitat", "Compartimentació seca i desmuntable. Plènum registrable per al manteniment de les "
                          "instal·lacions (excepte a A2 i V1)."],
    ], amples=[4.0, 12.7], titol="Prestacions concretades en aquesta fase")


# ====================================================================== 2
def memoria_constructiva(D):
    d = tot()
    R = d["R"]
    lt = d["lt"]
    D.h("2. Memòria constructiva", 1)

    D.h("2.1 Sustentació i estructura", 2)
    D.p("No es modifica cap element estructural. Els envans recolzen sobre la solera de formigó, que transmet les "
        "càrregues directament al terreny. El fals sostre penja del forjat de planta baixa amb ancoratges metàl·lics. "
        "L'única actuació amb funció resistent són les dues llindes metàl·liques dels buits nous al mur de bloc del pati, "
        "que es justifiquen a l'apartat 2.2.7.")

    # ------------------------------------------------------------------ 2.2
    D.h("2.2 Fàbriques i envans", 2)
    D.h("2.2.1 Criteris generals", 3)
    D.ll([
        ("Sistema:", "envans de plaques de guix laminat sobre estructura d'acer galvanitzat, muntats en sec segons la "
                     "UNE 102043. Totes les particions noves són d'aquest tipus. No es construeix cap envà de fàbrica."),
        ("Altura:", f"els envans van de la solera fins a la cara inferior del forjat. Es projecten per a una altura lliure "
                    f"de {fmt(H)} m. Totes les comprovacions (altura màxima del sistema, validesa de l'assaig de foc i volum "
                    f"dels locals) també es compleixen amb 3,90 m, l'altura màxima que fixa la guia."),
        ("Continuïtat:", "les plaques no s'interrompen a la cota del fals sostre. Així la compartimentació i l'aïllament "
                         "acústic són continus al plènum i no calen barreres addicionals per sobre del sostre."),
        ("Fàbriques:", "l'únic treball de fàbrica és l'obertura de dos buits al mur existent de bloc de formigó que dona "
                       "al pati (B1 al laboratori S1 i B2 al laboratori S3), amb llinda metàl·lica i repàs de brancals i ampit."),
        ("Modulació:", "estructura amb muntants cada 400 mm. Doble muntant a brancals de portes i a trobades especials."),
    ])

    D.h("2.2.2 Tipus d'envà", 3)
    D.p("Es defineixen quatre tipus segons la funció de cada partició. A la figura 1 es veu on va cada tipus.")
    D.taula(["Tipus", "Composició (de cara a cara)", "Gruix", "Pes", "EI", "RA", "Ús", "Longitud"], [
        ["T1", "2 BA 15 + muntant 70 @400 amb LM 65 + 2 BA 15", "130 mm", "54 kg/m²", "EI 90", "55 dBA",
         "Envans generals entre recintes i amb distribuïdors; tancament d'A1 (risc baix)", f"{fmt(lt['T1'])} m"],
        ["T2", "2 PPM 15 (H1) + muntant 70 @400 amb LM 65 + 2 BA 15", "130 mm", "54 kg/m²", "EI 90", "55 dBA",
         "Envans del laboratori humit S1 i del magatzem-assecador S2 (placa H1 cap al recinte humit)", f"{fmt(lt['T2'])} m"],
        ["T3", "2 PPF 15 (DF) + muntant 70 @400 amb LM 65 + 2 PPF 15", "130 mm", "56 kg/m²", "EI 120", "55 dBA",
         "Vestíbuls d'independència V1 i V2 i parets del magatzem d'etanol A2", f"{fmt(lt['T3'])} m"],
        ["T4", "Muntant 70 @400 autoportant + 2 PPF 15, separat 10 mm del mur", "110 mm", "28 kg/m²", "EI 120 (1)", "—",
         "Trasdossat dels murs perimetrals existents d'A2", f"{fmt(lt['T4'])} m"],
    ], amples=[1.0, 4.5, 1.3, 1.4, 1.3, 1.3, 4.4, 1.6], alinea="llcccclr", size=8,
        titol="Tipus d'envà. Prestacions segons el catàleg Placo (resum de prestacions dels envans d'estructura simple)")
    D.p("(1) Per al trasdossat T4 s'exigeix acreditar EI 120 des de l'interior d'A2 amb l'informe de classificació del "
        "fabricant. El trasdossat garanteix la resistència cap a l'aparcament i cap al nucli, sigui quina sigui la del mur de "
        "bloc existent, que no es coneix amb certesa.", size=9, italic=True)
    D.p("Totes les plaques tenen reacció al foc A2-s1,d0 o millor. Els envans BA, PPM i PPF formen part d'un mateix sistema "
        "constructiu del fabricant: canvia la placa, però la perfileria, la cargoleria i el muntatge són els mateixos. Això "
        "simplifica l'execució i el control.")

    D.h("2.2.3 Materials i components", 3)
    D.taula(["Component", "Especificació", "Norma de producte"], [
        ["Placa estàndard BA 15", "Placa de guix laminat tipus A, 15 mm, vores afinades, A2-s1,d0", "UNE-EN 520"],
        ["Placa hidròfuga PPM 15", "Placa tipus H1 (absorció d'aigua ≤ 5 %), 15 mm, A2-s1,d0", "UNE-EN 520"],
        ["Placa resistent al foc PPF 15", "Placa tipus DF (nucli reforçat amb fibra de vidre), 15 mm, A2-s1,d0", "UNE-EN 520"],
        ["Canals i muntants", "Acer galvanitzat Z140, gruix ≥ 0,6 mm; canal 70×30 i muntant 70×38", "UNE-EN 14195"],
        ["Perfil de sostre", "Perfil primari F-530 (45×16 mm), perfil perimetral en U de 30 mm", "UNE-EN 14195"],
        ["Aïllament", "Panell semirígid de llana mineral de 65 mm, no revestit, reacció A1", "UNE-EN 13162"],
        ["Cargols", "Autoroscants de cap de trompeta (25 i 45 mm) i xapa-xapa de 13 mm", "UNE-EN 14566"],
        ["Pasta i cinta de juntes", "Pasta d'assecat (general), hidròfuga (H1) i per a sistemes resistents al foc; "
                                   "cinta microperforada de paper i cinta guardavives amb reforç metàl·lic", "UNE-EN 13963"],
        ["Banda estanca", "Escuma de polietilè de cel·la tancada, autoadhesiva, de 45/70 mm", "—"],
        ["Segellat de juntes i passos", "Massilla acrílica intumescent, nòduls de llana de roca i collarins intumescents "
                                        "amb classificació EI segons l'element travessat", "UNE-EN 1366-3/-4"],
        ["Ancoratges", "A la solera, tac d'expansió de niló. Al forjat, ancoratge metàl·lic d'expansió (obligatori "
                       "als sistemes resistents al foc)", "DEE / ETA"],
    ], amples=[3.6, 10.3, 2.8], titol="Materials dels envans i falsos sostres")

    D.h("2.2.4 Justificació mecànica", 3)
    w = 0.54 * H
    D.p(f"**Altura màxima.** Amb una altura de {fmt(H)} m, els envans d'estructura simple amb muntant de 70 mm i doble "
        f"placa de 15 mm admeten, segons el catàleg del fabricant, 3,85 m amb muntants cada 600 mm i 4,25 m amb muntants "
        f"cada 400 mm. Com que l'altura del projecte coincideix amb el límit per a muntants a 600 mm, es projecta "
        f"la separació de 400 mm. Així hi ha un marge del {fmt((4.25 / H - 1) * 100, 0)} % i també es compleix si "
        f"l'altura real arribés a 3,90 m.")
    D.p("**Validesa de l'assaig de foc.** Les classificacions EI del catàleg valen fins a 4,00 m d'altura (UNE-EN 1364-1). "
        "Les altures d'aquest projecte en queden per sota.")
    D.p(f"**Càrrega sobre la solera.** El pes propi de l'envà és d'uns 0,54 kN/m², que equival a {fmt(w)} kN/m lineals. "
        "Aquesta càrrega va a la solera de formigó i d'aquí al terreny, i no afecta l'estructura.")
    D.p("**Càrregues penjades.** S'apliquen els límits del fabricant per a càrregues fixades directament a la placa: com a "
        "màxim 30 kg per ancoratge, ancoratges separats almenys 40 cm, un mínim de dos per element i una càrrega "
        "distribuïda ≤ 75 kg/m. Als laboratoris S1, S3 i S9 i a les sales A1 i A2 hi haurà prestatgeries murals i armaris "
        "penjats. En aquests trams es col·locarà un reforç horitzontal entre muntants (perfil d'acer galvanitzat o "
        "travesser de fusta tractada) entre 0,80 i 2,10 m d'altura, i les càrregues es fixaran a aquest reforç. La "
        "situació concreta dels reforços es concretarà amb els usuaris abans de tancar la segona cara.")
    D.p("**Juntes de dilatació.** El fabricant recomana una junta de dilatació cada 15 m de longitud contínua. L'envà "
        "longitudinal entre el D1 i els magatzems S7, S8, A3 i A4 fa 22,10 m. S'hi disposa una junta de dilatació "
        "alineada amb l'envà S8 | A3 (x ≈ 11,65 m), executada amb perfil específic o amb dues plaques separades 12 mm i "
        "segellat elàstic. En l'envà T3 i al fals sostre FT-3 la junta ha de tenir la mateixa resistència al foc que "
        "l'element (cordó de llana de roca i massilla intumescent).")

    D.h("2.2.5 Justificació acústica", 3)
    D.p("El DB-HR no és d'aplicació perquè es tracta d'una reforma parcial que no és integral (Projecte Bàsic, apartat "
        "3.6). Tot i així, s'ha cuidat l'aïllament entre recintes per a la confidencialitat i el confort de treball. Els "
        "envans T1, T2 i T3 tenen un índex global d'aïllament RA de 55 dBA segons el catàleg (amb llana mineral). "
        "Aquest valor supera els 50 dBA que el DB-HR demana entre unitats d'ús diferents d'un edifici nou.")
    D.p("Perquè l'aïllament real s'acosti al de catàleg cal executar bé els detalls: banda estanca a tot el perímetre, "
        "juntes de coronació segellades, caixes de mecanismes no enfrontades a les dues cares (desplaçament ≥ 60 cm) i "
        "segellat de tots els passos d'instal·lacions. Com que l'envà arriba fins al forjat, el soroll no passa d'un "
        "recinte a l'altre pel plènum.")

    D.h("2.2.6 Justificació de la resistència al foc", 3)
    D.p("Les exigències surten del DB-SI (secció SI 1, apartat 3.1 d'aquesta memòria) i el sistema escollit per a cada "
        "element les compleix amb aquesta acreditació:")
    D.taula(["Element", "Exigència DB-SI", "Solució", "Acreditació"], [
        ["Parets del magatzem A2 (risc mitjà)", "EI 120", "T3 / T4", "Informe de classificació UNE-EN 13501-2 (assaig UNE-EN 1364-1)"],
        ["Parets dels vestíbuls V1 i V2", "EI 120 (def. de vestíbul d'independència)", "T3", "Ídem"],
        ["Parets del magatzem A1 (risc baix)", "EI 90", "T1 / T3", "Catàleg del fabricant: EI 90 amb 2 BA 15"],
        ["Resta d'envans", "Sense exigència (mateix sector)", "T1 / T2 (EI 90)", "Catàleg del fabricant"],
        ["Sostre d'A2 i V1", "EI 120", "Forjat REI 120 existent + fals sostre FT-3 EI 120", "Assaig UNE-EN 1364-2 del sistema de sostre"],
        ["Juntes de coronació i trobades", "La de l'element", "Llana de roca + massilla intumescent", "UNE-EN 1366-4"],
        ["Passos d'instal·lacions", "La de l'element travessat", "Segellats i collarins EI 120", "UNE-EN 1366-3"],
    ], amples=[4.2, 3.4, 3.8, 5.3], titol="Resistència al foc exigida i solució adoptada")
    D.p("Els envans de tipus T1 amb placa BA ja aconsegueixen EI 90. Per això tota la compartimentació de la planta ofereix "
        "una resistència alta encara que no s'exigeixi. Es fa per seguretat i perquè els usos de les sales puguin canviar "
        "en el futur. La placa DF només s'utilitza on cal EI 120, de manera que no s'encareix la resta d'envans.")

    D.h("2.2.7 Fàbriques: buits nous al mur del pati", 3)
    D.p(f"Al mur de bloc de formigó de 20 cm que separa l'àmbit del pati interior s'obren dos buits de "
        f"{fmt(G.HUECOS_PATIO[0][3])} × {fmt(G.HUECOS_PATIO[0][4])} m: el B1 al laboratori S1 i el B2 al laboratori S3. "
        f"L'ampit queda a {fmt(G.HUECO_AMPIT)} m i la llinda a {fmt(G.HUECO_LLINDA)} m. La seqüència d'execució és la següent:")
    D.ll(["Comprovar, amb cales, que el mur no és portant i que no hi passen instal·lacions. Si el mur rep càrregues del "
          "forjat, cal aturar l'obra i avisar la direcció d'obra.",
          "Apuntalar provisionalment el mur per sobre del buit.",
          "Obrir regates a les dues cares a l'altura de la llinda i col·locar els dos perfils UPN 120 (longitud 2,40 m, "
          "recolzament de 0,20 m a cada costat), units amb platines soldades i rebuts amb morter M-10.",
          "Quan el morter hagi adormit (48 h), tallar el bloc amb disc i enderrocar-lo a mà.",
          "Massissar amb morter les cel·les dels blocs als brancals i a l'ampit, i regularitzar-ne les cares per rebre la fusteria.",
          "Retirar l'apuntalament i carregar la runa al contenidor de residus inerts."], num=True)
    q = 3.8
    L = 2.20
    M = 1.35 * q * L ** 2 / 8
    W = 2 * 60.7
    sig = M * 1e6 / (W * 1e3)
    I = 2 * 364e-8
    flt = 5 * q * 1e3 * L ** 4 / (384 * 210e9 * I) * 1000
    D.p(f"**Càlcul de la llinda.** Se suposa que la llinda carrega tota l'altura de mur que té per sobre, de "
        f"{fmt(H - G.HUECO_LLINDA)} m, sense comptar amb l'efecte arc. Amb un pes del bloc revestit de 2,6 kN/m² la "
        f"càrrega és q = {fmt(q, 1)} kN/m. Amb una llum de càlcul L = {fmt(L)} m i γ = 1,35 resulten "
        f"M<sub>Ed</sub> = {fmt(M)} kN·m. Amb dos UPN 120 (W = {fmt(W, 1)} cm³, acer S275JR), la tensió és "
        f"σ = {fmt(sig, 1)} MPa ≤ 275/1,05 = 262 MPa. La fletxa és de {fmt(flt)} mm, inferior a L/500 = "
        f"{fmt(L * 1000 / 500, 1)} mm. La llinda compleix amb molt marge. La secció s'escull perquè s'adapti a l'amplada "
        "del bloc i es pugui recolzar bé, no per resistència.".replace("<sub>Ed</sub>", "Ed"))

    D.h("2.2.8 Trobades i detalls constructius", 3)
    D.taula(["Trobada", "Solució"], [
        ["Envà – solera", "Canal inferior sobre banda estanca, fixada amb tacs cada 60 cm com a màxim (mínim 3 per canal). "
                          "Placa separada 10–15 mm del paviment acabat perquè no pugi la humitat. Al laboratori S1 "
                          "es col·loca un sòcol sanitari d'epoxi."],
        ["Envà – forjat", "Canal superior fixat al forjat amb ancoratge metàl·lic d'expansió cada 60 cm, sobre banda "
                          "estanca. Als envans T3 i T4 es deixa una junta de 10 mm per absorbir la fletxa del forjat, "
                          "farcida de llana de roca i segellada amb massilla intumescent per les dues cares."],
        ["Envà – pilar", "L'envà arriba fins al pilar amb muntant d'arrencada fixat al formigó i banda estanca. Els pilars "
                         "que queden dins d'un recinte es deixen vistos i pintats."],
        ["Envà – mur existent", "Muntant d'arrencada fixat al mur sobre banda estanca. En els tipus T3 es segella "
                                "la junta vertical amb massilla intumescent."],
        ["Encreuaments en T i en L", "Les plaques de l'envà que continua passen per davant. L'envà que hi arriba es fixa "
                                     "amb muntant addicional. Cantonera metàl·lica en angles sortints."],
        ["Buits de porta", "Doble muntant als brancals, de solera a forjat, i travesser de canal a la llinda amb "
                           "prolongació de 20 cm. Premarc metàl·lic de la porta resistent al foc fixat a l'estructura de "
                           "l'envà segons l'informe d'assaig de la porta."],
        ["Envà – fals sostre", "El fals sostre arriba fins a l'envà ja acabat amb perfil perimetral en U. Junta perimetral "
                               "tractada amb cinta. A FT-3, junta segellada amb massilla intumescent."],
        ["Passos d'instal·lacions", "Als envans sense exigència: tall net i segellat acústic. Als envans EI: segellat "
                                    "intumescent EI 120 (cables), collarí intumescent (tubs combustibles) o comporta "
                                    "tallafocs (conductes)."],
    ], amples=[3.4, 13.3], titol="Solucions de trobada (es grafiaran als plànols de detall)")

    D.h("2.2.9 Procés d'execució i toleràncies", 3)
    D.p("**Condicions prèvies.** Abans de començar s'ha de comprovar que l'àmbit està tancat i sec, que les xarxes "
        "soterrades i la solera estan acabades, que les instal·lacions que van per dins dels envans estan definides i que "
        "s'han replantejat i marcat al forjat els eixos dels envans. Les plaques s'emmagatzemen planes, sobre "
        "travessers, en un lloc sec i protegit.")
    D.p("**Ordre de treball.** El muntatge segueix aquest ordre:")
    D.ll(["Replanteig dels envans al terra i al forjat; marcatge de portes i passos.",
          "Fixació de canals amb banda estanca i col·locació de muntants a 400 mm.",
          "Primera cara de plaques (primera i segona capa a trencajunt, juntes desplaçades ≥ 40 cm).",
          "Pas d'instal·lacions per dins de l'envà, reforços per a càrregues i col·locació de la llana mineral.",
          "Inspecció de la cambra per la direcció d'execució abans de tancar (punt d'aturada).",
          "Segona cara de plaques, juntes i cantoneres; segellats de coronació i de passos.",
          "Fals sostre (vegeu el 2.3.6) i tractament final de juntes amb nivell de qualitat Q2."], num=True)
    D.taula(["Paràmetre", "Tolerància admesa"], [
        ["Replanteig (posició de l'eix)", "± 10 mm respecte de les cotes de plànol"],
        ["Desplom de l'envà", "≤ 5 mm en tota l'altura"],
        ["Planor del parament (regle de 2 m)", "≤ 3 mm (acabat Q2)"],
        ["Separació de muntants", "400 mm ± 10 mm; cap muntant a més de 410 mm del veí"],
        ["Separació de cargols", "≤ 250 mm a la capa exterior i ≤ 750 mm a la interior"],
        ["Desplaçament de juntes entre capes", "≥ 400 mm"],
        ["Junta de les plaques amb el paviment", "10–15 mm"],
    ], amples=[6.5, 10.2], titol="Toleràncies d'execució (criteri basat en la UNE 102043)")

    # ------------------------------------------------------------------ 2.3
    D.h("2.3 Falsos sostres", 2)
    D.h("2.3.1 Criteris", 3)
    D.p(f"Es manté el criteri del Projecte Bàsic: fals sostre continu de PGL a {fmt(G.H_FT)} m del paviment acabat. Per "
        f"sobre queda un plènum d'uns {fmt(H - G.H_FT)} m, on passen els conductes de ventilació, les canonades dels "
        "fan-coils, les safates elèctriques i la xarxa de detecció. El sostre continu té aquests avantatges respecte "
        "d'un de registrable de plaques desmuntables: és més net (cosa important en laboratoris), té una sola "
        "superfície per pintar i es pot fer resistent al foc. L'accés a les instal·lacions es garanteix amb "
        "trampilles col·locades a les claus, les comportes i els fan-coils.")
    D.figura(FIG + "esquema_sostres.png", 16.5, "Tipus de fals sostre per recinte (FT-1 general, FT-2 hidròfug, FT-3 "
                                               "resistent al foc EI 120). Font: elaboració pròpia.")
    D.h("2.3.2 Tipus de fals sostre", 3)
    a = d["amid"]
    sup = {k: sum(l[-1] for l in a[k]) for k in ("05.01", "05.02", "05.03")}
    D.taula(["Tipus", "Composició", "Pes aprox.", "Prestacions", "Recintes", "Superfície"], [
        ["FT-1", "1 BA 15 sobre perfils F-530 cada 500 mm, penjades cada 1,0 m", "15 kg/m²", "A2-s1,d0", "Tots els no "
         "indicats", f"{fmt(sup['05.01'])} m²"],
        ["FT-2", "1 PPM 15 (H1) sobre F-530 cada 500 mm; juntes hidròfugues", "15 kg/m²", "A2-s1,d0; humitat mitjana",
         "S1", f"{fmt(sup['05.02'])} m²"],
        ["FT-3", "2 PPF 15 (DF) a trencajunt sobre F-530 cada 400 mm, penjades cada 0,8 m, ancoratges metàl·lics, sense "
         "registres", "30 kg/m²", "EI 120 (interior → plènum); A2-s1,d0", "A2 i V1", f"{fmt(sup['05.03'])} m²"],
    ], amples=[1.2, 5.6, 1.6, 3.4, 2.5, 2.1], alinea="lllllr", titol="Tipus de fals sostre")

    D.h("2.3.3 Justificació", 3)
    D.p("**Mecànica.** El pes de FT-1 és d'uns 15 kg/m². Amb 1,8 penjades/m², cada penjada suporta uns 8 kg. En FT-3, "
        "amb 30 kg/m² i 3,2 penjades/m², la càrrega també és inferior a 10 kg per penjada. Les dues són molt inferiors a "
        "la capacitat de la vareta Ø 6 i de la forquilla F-530. El fals sostre no suporta cap instal·lació: les "
        "lluminàries de més de 3 kg, els fan-coils, els conductes i les safates tenen suport propi fixat al forjat. "
        "La càrrega total sobre el forjat (fals sostre + instal·lacions) és de 0,25 a 0,40 kN/m², la mateixa que es "
        "va considerar al Projecte Bàsic.")
    D.p("**Foc al magatzem d'etanol.** La resistència EI 120 del sostre d'A2 ja la dona el forjat de formigó (REI 120), "
        "perquè els envans T3 arriben fins al forjat. El fals sostre FT-3 hi afegeix una segona barrera: protegeix el "
        "plènum i els ancoratges de les instal·lacions, evita que un incendi de líquid inflamable arribi a la cara del "
        "forjat i evita que els elements del plènum caiguin sobre el recinte en els primers minuts. Per això:")
    D.ll(["El sistema s'ha d'acreditar amb un informe de classificació EI 120 (UNE-EN 13501-2) per a exposició des de sota, "
          "obtingut amb assaig segons la UNE-EN 1364-2, amb plènum i llum iguals o més desfavorables que els de l'obra. "
          "La composició descrita (2 PPF 15 sobre F-530) és la de referència. Si l'assaig del fabricant exigeix una "
          "altra configuració (més capes, llana mineral o perfils més junts), aquesta prevaldrà.",
          "No s'hi admeten trampilles, lluminàries encastades ni difusors. Les lluminàries (aptes per a la classificació "
          "de zona que es determini), els detectors i els difusors van fixats per sota del sostre o en caixes protegides "
          "assajades.",
          "Al plènum d'A2 no hi passen instal·lacions d'altres recintes. Els conductes d'extracció d'A2 travessen el sostre "
          "amb comporta tallafocs o conducte EI 120.",
          "Les penjades es fan amb ancoratges metàl·lics d'expansió. No s'admeten tacs de plàstic perquè perden la "
          "capacitat amb la temperatura."])
    D.p("**Reacció al foc.** Totes les plaques són A2-s1,d0. El plènum, que és un espai ocult, té parets i sostre de "
        "formigó i PGL (A1/A2). Les canalitzacions elèctriques seran de cable no propagador de l'incendi, amb baixa "
        "emissió de fums i opacitat reduïda (REBT, ITC-BT-28).")
    D.p("**Humitat.** Al laboratori S1 (rentat de mostres) l'ambient és d'humitat mitjana i hi haurà vapor puntual. Es "
        "fa servir placa H1 i pasta hidròfuga. La perfileria té el galvanitzat Z140 normal i l'extracció pròpia del recinte "
        "manté la humitat relativa per sota del 70 %. Si l'ús real portés a humitat alta continuada, s'hauria de passar a "
        "placa de ciment o de guix amb fibra de vidre (tipus Glasroc X).")

    D.h("2.3.4 Registres i integració d'instal·lacions", 3)
    tr = sum(l[1] for l in a["05.04"])
    D.p(f"Es preveuen {tr} trampilles de registre a FT-1 i FT-2: una per recinte i sis al distribuïdor D1, que és per on "
        "passen els troncals de ventilació i electricitat. La posició definitiva es fixarà quan el projecte "
        "d'instal·lacions sigui definitiu, i s'han de situar sota les vàlvules, comportes i caixes de connexió. Els forats "
        "per a lluminàries, difusors i detectors es fan en obra, amb serra de corona, i les peces de més de 3 kg es "
        "pengen del forjat. Al D1 també es fa una junta de dilatació del sostre alineada amb la de l'envà longitudinal.")

    D.h("2.3.5 Instruccions d'execució", 3)
    D.ll(["Començar quan els envans hagin rebut la primera capa de pasta, les instal·lacions del plènum estiguin provades "
          "i el recinte estigui tancat i sec.",
          "Marcar la cota de 2,70 m amb nivell làser a tot el perímetre i fixar-hi el perfil perimetral en U, amb tacs cada 60 cm.",
          "Replantejar al forjat les línies de penjades: cada 1,0 m (FT-1/FT-2) o cada 0,8 m (FT-3), amb la primera a menys de 25 cm del perímetre.",
          "Col·locar els ancoratges metàl·lics, les varetes roscades i les forquilles. Penjar els perfils F-530 (a 500 o "
          "400 mm), empalmar-los amb peça d'unió i nivellar amb les forquilles (tolerància ± 2 mm/2 m).",
          "Cargolar les plaques en perpendicular als perfils, amb les juntes de testa desplaçades i cargols cada 170–200 mm. "
          "A FT-3, la segona capa va a trencajunt amb la primera i té cargols més llargs.",
          "Segellar la trobada perimetral (intumescent a FT-3). Fer les obertures per a registres i mecanismes, tractar "
          "les juntes (Q2) i deixar el sostre preparat per pintar.",
          "Abans de tancar el plènum, la direcció d'execució ha de revisar el sostre i s'ha de fer un reportatge fotogràfic de "
          "les instal·lacions que hi queden ocultes (punt d'aturada)."], num=True)

    D.h("2.3.6 Manteniment bàsic", 3)
    D.p("Les instruccions per a l'usuari es detallen a l'annex 3. Les principals són aquestes:")
    D.ll(["Accedir al plènum només per les trampilles. No s'ha de recolzar ni penjar res del fals sostre.",
          "No foradar el sostre FT-3 d'A2 i V1. Qualsevol actuació l'ha d'executar una empresa especialitzada, que ha de "
          "reconstruir el sistema tal com es va assajar i deixar-ne constància al llibre de l'edifici.",
          "Fer una inspecció visual anual de fissures, taques d'humitat i despreniments. Si apareixen taques, s'ha de "
          "localitzar la fuita abans de reparar la placa.",
          "Netejar amb un drap humit i pintar cada 5–8 anys amb pintura plàstica (o epoxi a A2, segons el Bàsic)."])

    D.h("2.4 Resta de sistemes", 2)
    D.p("Els sistemes que no formen part de l'abast d'aquesta fase es mantenen tal com es van definir al Projecte "
        "Bàsic (apartats 2.2 i 2.3). Es desenvoluparan en les entregues següents.")
    D.taula(["Sistema", "Solució (Projecte Bàsic)"], [
        ["Paviments", "Morter autoanivellant de 45 mm i paviment continu d'epoxi (BFL-s1, classe de lliscament segons SUA 1)"],
        ["Fusteria interior", "Portes metàl·liques EI2 30-C5 en general, EI2 45-C5 a A1, EI2 90-C5 a A2 i EI2 60-C5 a P16, "
                              "amb tancaporta i retenidors a les que hagin d'estar obertes"],
        ["Fusteria exterior", "Alumini amb trencament de pont tèrmic (Uw ≤ 1,8 W/m²K) i vidre laminat de seguretat als buits B1 i B2"],
        ["Revestiments", "Pintura plàstica, pintura rentable als laboratoris i pintura epoxi a A2"],
        ["Instal·lacions", "Fan-coils connectats a la producció central, ventilació de doble flux, extracció específica a "
                           "S1 i A2, fontaneria, sanejament, electricitat, telecomunicacions i PCI (BIE, detecció, "
                           "alarma i CO2 a A2)"],
    ], amples=[3.4, 13.3], titol="Resta de sistemes constructius i d'instal·lacions")


# ====================================================================== 3
def cte(D):
    d = tot()
    R = d["R"]
    D.h("3. Compliment del Codi Tècnic de l'Edificació", 1)
    D.p("Segons la guia de la pràctica, només es desenvolupa completament el DB-SI. La resta de documents bàsics "
        "s'indiquen amb l'abast que tenen en aquesta reforma i es remeten al Projecte Bàsic, que ja els va justificar.")
    D.taula(["Document", "Aplicació a la reforma", "On es justifica"], [
        ["DB-SE Seguretat estructural", "Compatibilitat de càrregues i llindes dels buits", "PB 3.1 i apartat 2.2.7"],
        ["DB-SI Seguretat en cas d'incendi", "Aplicació completa a l'àmbit", "Apartat 3.1 (desenvolupat)"],
        ["DB-SUA Seguretat d'utilització i accessibilitat", "Aplicació a l'àmbit reformat", "PB 3.3"],
        ["DB-HS Salubritat", "HS3, HS4 i HS5", "PB 3.4"],
        ["DB-HE Estalvi d'energia", "HE1 als buits nous; HE2 (RITE) i HE3", "PB 3.5"],
        ["DB-HR Protecció davant el soroll", "No s'aplica (reforma no integral)", "PB 3.6 i apartat 2.2.5"],
    ], amples=[5.8, 6.4, 4.5], titol="Índex del compliment del CTE")

    D.h("3.1 DB-SI Seguretat en cas d'incendi", 2)
    D.taula(["Dada", "Valor"], [
        ["Normativa", "CTE DB-SI, versió vigent (RD 314/2006 amb modificacions posteriors)"],
        ["Ús característic de l'edifici", "Docent (centre universitari de recerca), segons el criteri del Projecte Bàsic"],
        ["Situació de l'àmbit", "Planta soterrani, sota rasant; evacuació ascendent"],
        ["Superfície construïda / útil de l'àmbit", f"{fmt(526.27)} m² / {fmt(d['util'])} m²"],
        ["Altura lliure considerada", f"{fmt(H)} m de disseny; comprovació de locals amb 3,90 m"],
        ["Altura d'evacuació ascendent", f"≈ {fmt(H + 0.30)} m"],
        ["Superfície construïda de l'edifici", "10.142 m²"],
    ], amples=[6, 10.7], titol="Dades de partida per al DB-SI")

    # SI 1
    D.h("SI 1 – Propagació interior", 3)
    D.p("**Sectors.** L'àmbit forma part del sector d'incendi del soterrani, d'ús docent, que està molt per sota dels "
        "4.000 m² de la taula 1.1. La separació amb altres sectors es manté: el forjat de planta baixa és REI 120 i els murs "
        "cap a l'aparcament són EI 120 (existents). La comunicació amb l'aparcament, que és un sector independent, es fa "
        "pel vestíbul d'independència V2, amb parets T3 (EI 120) i dues portes EI2 30-C5 (P14 i P15). L'ascensor existent "
        "té vestíbul propi i no es modifica.")
    D.p("**Locals i zones de risc especial.** Per classificar els magatzems amb la taula 2.1 es fa servir el volum "
        "construït amb l'altura real fins al forjat, perquè els envans hi arriben i el plènum forma part del recinte. "
        "Com que la guia fixa una altura inferior a 3,90 m sense concretar-la, es comprova amb 3,90 m, que és el cas més "
        "desfavorable. Així la classificació és vàlida per a qualsevol altura real inferior.")
    files = []
    for c, r in R.items():
        if r["us"] != "alm":
            continue
        v = r["v390"]
        if v <= 100:
            cl = "No és local de risc especial"
        elif v <= 200:
            cl = "Risc baix"
        elif v <= 400:
            cl = "Risc mitjà"
        else:
            cl = "Risc alt"
        files.append([c, r["nom"], r["cons"], f1(r["v385"]), f1(v), cl])
    D.taula(["Codi", "Recinte", "S. constr. (m²)", f"V a {fmt(H)} m", "V a 3,90 m", "Classificació (taula 2.1)"], files,
            amples=[1.2, 5.6, 2.2, 2.0, 2.0, 3.7], alinea="llrrrl", negretes=(),
            titol="Classificació dels magatzems (taula 2.1: magatzems d'elements combustibles)")
    D.p("Els laboratoris S1, S3 i S9 no són locals de risc especial. A la taula de treball hi ha petites quantitats de "
        "reactius, que s'han de guardar en armaris de seguretat homologats (UNE-EN 14470-1) quan siguin inflamables. "
        "Els distribuïdors i vestíbuls tenen ocupació nul·la i no tenen càrrega de foc.")
    D.p(f"El magatzem A2 és local de **risc especial mitjà** pel volum ({f1(R['A2']['v390'])} m³). A més, conté etanol "
        "(líquid inflamable de classe B segons la ITC MIE APQ-1). La quantitat màxima s'ha de fixar per escrit amb el "
        "Grup de Biodiversitat abans de l'obra. Si supera els límits d'exclusió de la ITC, l'emmagatzematge s'haurà de "
        "tramitar segons el RD 656/2017 i s'haurà d'estudiar la classificació de zones ATEX. Totes dues qüestions "
        "figuren a l'annex 1 com a dades pendents de confirmar.")
    D.p(f"El magatzem A1 és local de **risc especial baix** ({f1(R['A1']['v390'])} m³ ≤ 200 m³). Aquest marge "
        "s'ha aconseguit desplaçant l'envà A1 | S9 (canvi 2 de l'apartat 1.5).")
    D.taula(["Condició (taula 2.2)", "A1 – risc baix", "A1 – projecte", "A2 – risc mitjà", "A2 – projecte"], [
        ["Resistència de l'estructura portant", "R 90", "R 120 (existent)", "R 120", "R 120 (existent)"],
        ["Parets i sostres", "EI 90", "EI 90 (T1, T3) + forjat REI 120", "EI 120", "EI 120 (T3, T4) + forjat REI 120 + FT-3 EI 120"],
        ["Vestíbul d'independència", "No", "No", "Sí", "Sí: V1 (parets T3, FT-3)"],
        ["Portes", "EI2 45-C5", "EI2 45-C5 (P12)", "2 × EI2 30-C5", "P16 EI2 60-C5 + P17 EI2 90-C5"],
        ["Recorregut fins a la sortida del local", "≤ 25 m", f"{fmt(d['int_A1'], 1)} m", "≤ 25 m", f"{fmt(d['int_A2'], 1)} m"],
    ], amples=[4.2, 2.3, 3.4, 2.3, 4.5], size=8, titol="Condicions dels locals de risc especial")
    D.p("**Espais ocults i passos d'instal·lacions.** La compartimentació continua fins al forjat. Els elements de "
        "compartimentació (parets d'A1, A2, V1 i V2) es travessen amb solucions que mantenen la resistència de "
        "l'element: comportes tallafocs als conductes, segellats intumescents als cables i collarins als tubs "
        "combustibles. Al pressupost se'n preveuen 8 de cables i 4 de canonades. Els passos de menys de 50 cm² queden exclosos de l'exigència, "
        "però també se segellen.")
    D.taula(["Situació", "Parets i sostres: exigència / projecte", "Sòls: exigència / projecte"], [
        ["Zones ocupables (laboratoris, magatzems, distribuïdors)", "C-s2,d0 / A2-s1,d0", "EFL / BFL-s1"],
        ["Locals de risc especial (A1, A2) i vestíbuls", "B-s1,d0 / A2-s1,d0", "BFL-s1 / BFL-s1"],
        ["Espais ocults no estancs (plènum)", "B-s3,d0 / A1–A2-s1,d0", "BFL-s2 / A1 (formigó)"],
    ], amples=[7, 5.2, 4.5], titol="Reacció al foc dels revestiments (taula 4.1)")

    D.h("SI 2 – Propagació exterior", 3)
    D.p("No s'aplica. No es modifiquen ni la façana ni la coberta. Els buits B1 i B2 donen al pati interior i no queden "
        "enfrontats a buits d'altres sectors ni d'escales protegides.")

    D.h("SI 3 – Evacuació d'ocupants", 3)
    D.p("**Ocupació.** Es fa servir la taula 2.1 amb el criteri del Bàsic: 5 m²/persona als laboratoris, 40 m²/persona als "
        "magatzems i ocupació nul·la als distribuïdors i vestíbuls (s'hi està de manera alternativa).")
    files = [[c, r["nom"], r["util"], {"lab": "5", "alm": "40", "nul": "—"}[r["us"]], str(r["oc"])]
             for c, r in R.items()]
    tot_oc = sum(r["oc"] for r in R.values())
    D.taula(["Codi", "Recinte", "S. útil (m²)", "Densitat (m²/p)", "Ocupants"], files, amples=[1.2, 7.0, 2.6, 2.6, 2.4],
            alinea="llrcr", total=["", "Total", d["util"], "", str(tot_oc)], titol="Càlcul de l'ocupació")
    D.p("**Sortides i recorreguts.** Hi ha tres sortides de planta: S-1, al nucli de l'escala protegida (per la porta "
        "existent PE2 o, per al magatzem A2, per V1 i P16); S-2, al pati interior (PE1); i S-3, a l'aparcament pel vestíbul "
        "V2 (P15). Les longituds s'han calculat sobre el model de la planta amb un algorisme de camins mínims en "
        "malla de 5 cm que esquiva envans, pilars i portes. Per a cada recinte s'ha pres el punt més allunyat.")
    files = []
    for c, r in R.items():
        alt = "—" if math.isinf(r["alt"]) else f1(r["alt"])
        blq = "Una sola sortida (≤ 25 m)" if math.isinf(r["bloq"]) else f1(r["bloq"])
        files.append([c, f1(r["rec"]), alt, blq])
    mx = max(r["rec"] for r in R.values())
    mxa = max(r["alt"] for r in R.values() if not math.isinf(r["alt"]))
    mxb = max(r["bloq"] for r in R.values() if not math.isinf(r["bloq"]))
    D.taula(["Recinte", "Fins a la sortida més propera (m)", "Fins a punt amb 2 alternatives (m)",
             "Amb una sortida bloquejada (m)"], files, amples=[2.2, 4.6, 4.6, 5.3], alinea="lrrr",
            total=["Màxim", f1(mx), f1(mxa), f1(mxb)],
            titol="Longitud dels recorreguts d'evacuació (límits: 50 m fins a sortida; 25 m fins a punt amb alternatives)")
    D.p(f"Tots els recorreguts compleixen la taula 3.1: el màxim fins a una sortida és de {f1(mx)} m (≤ 50 m) i el màxim "
        f"fins a un punt amb dos recorreguts alternatius és de {f1(mxa)} m (≤ 25 m). Els recorreguts des de D1 es "
        f"consideren alternatius perquè s'hi arriba a sortides en sentits oposats. Encara que es bloquegi una de les "
        f"sortides, el recorregut més llarg és de {f1(mxb)} m. El magatzem A2 i el vestíbul V1 només tenen una sortida, "
        f"amb un recorregut de {f1(R['A2']['rec'])} m. Compleixen el límit de 25 m per a recintes amb una sola sortida i "
        f"una ocupació inferior a 100 persones. V1 només serveix A2 i no forma part de cap altre recorregut d'evacuació, "
        f"tal com exigeix la definició de vestíbul d'independència.")
    D.p("**Dimensionament.** Amb 34 ocupants, totes les amplades es dimensionen pels mínims absoluts de la taula 4.1: "
        "portes ≥ 0,80 m (es projecten fulles de 0,90 m, i de 2 × 0,70 m a P14 i P15), passadissos ≥ 1,00 m (el D1 en té "
        "2,28–2,30 i el D2 ≥ 1,20). L'escala protegida existent té capacitat per a més de 160 persones en evacuació "
        "ascendent. Cap sortida no ha d'evacuar més de 100 persones, ni tan sols amb la hipòtesi de bloqueig.")
    D.p("**Protecció de l'escala.** Per a evacuació ascendent amb h ≤ 6 m i menys de 100 persones, la taula 5.1 admetria "
        "una escala no protegida. L'escala existent és protegida i no es modifica. Té dos accessos al soterrani des "
        "d'espais sense ocupació pròpia (D1 i el vestíbul de l'ascensor). La porta P16 es puja a EI2 60-C5.")
    D.p("**Portes.** Les portes dels recintes (≤ 8 ocupants) obren cap a dins. Les de sortida de planta i les de V2 obren "
        "en el sentit de l'evacuació, amb maneta o polsador (UNE-EN 179). Les portes EI tenen tancaporta (C5) i, si han "
        "d'estar obertes, retenidor connectat a la detecció.")
    D.p("**Senyalització, control de fum i persones amb discapacitat.** Hi haurà senyals de sortida i de recorregut segons "
        "la UNE 23034, fotoluminescents (UNE 23035-4). No s'exigeix control de fum. Amb una altura d'evacuació inferior a "
        "14 m no calen zones de refugi. L'itinerari fins a S-2 i S-3 és accessible i sense graons.")

    D.h("SI 4 – Instal·lacions de protecció contra incendis", 3)
    D.taula(["Instal·lació", "Exigència (taula 1.1)", "Projecte"], [
        ["Extintors portàtils", "21A-113B a ≤ 15 m de qualsevol origen; un a l'exterior de cada local de risc especial",
         "3 extintors 21A-113B al D1 i 1 al D2; 2 de CO2 (34B) al quadre elèctric i al costat de V1"],
        ["Boques d'incendi equipades", "Docent > 2.000 m² (edifici: 10.142 m²)", "2 BIE de 25 mm al D1, connectades a la xarxa de l'edifici"],
        ["Sistema d'alarma", "Docent > 1.000 m²", "Polsadors i sirenes connectats a la central de l'edifici"],
        ["Sistema de detecció", "Docent > 5.000 m²: tot l'edifici", "Detectors òptics a tots els recintes i al plènum del D1"],
        ["Extinció automàtica", "No exigida", "CO2 per inundació total a A2 (millora del Projecte Bàsic)"],
        ["Hidrants exteriors", "Segons la superfície de l'edifici", "Existents al complex"],
    ], amples=[3.6, 6.3, 6.8], titol="Dotació d'instal·lacions de protecció contra incendis")
    D.p("Les botelles de CO2 s'ubicaran en un armari compartimentat EI 120 situat al vestíbul de l'ascensor o al D1, fora "
        "del local protegit, amb accés directe per al manteniment. La ubicació exacta s'ha de validar amb la direcció "
        "facultativa. El sistema tindrà prealarma, retard, polsador d'aturada i senyal exterior, segons el Projecte Bàsic. "
        "El fals sostre FT-3 no té obertures, de manera que les canonades i els difusors de CO2 van per sota del sostre, "
        "fixats al forjat amb varetes que el travessen amb segellat intumescent. Les instal·lacions compliran el RIPCI "
        "(RD 513/2017).")

    D.h("SI 5 – Intervenció dels bombers", 3)
    D.p("La reforma no modifica les condicions d'aproximació, l'entorn ni l'accessibilitat per façana. Es mantenen les "
        "justificades al Projecte Bàsic.")

    D.h("SI 6 – Resistència al foc de l'estructura", 3)
    D.p("L'estructura existent de formigó armat té R 120, que és la resistència exigida per a ús docent sota rasant i "
        "per a locals de risc mitjà. Les llindes metàl·liques dels buits del pati són elements secundaris d'un mur no "
        "portant. Si fallessin no afectarien l'estabilitat global ni la compartimentació, i no se'ls exigeix "
        "resistència al foc. Tot i així, quedaran protegides per l'enguixat i pel trasdossat interior del buit.")

    D.h("4. Compliment d'altres reglaments", 1)
    D.taula(["Reglament", "Aplicació en aquest projecte"], [
        ["RD 513/2017, RIPCI", "Instal·lacions de PCI, empresa instal·ladora habilitada; productes amb marcatge CE"],
        ["RD 656/2017, APQ (ITC MIE APQ-1)", "Emmagatzematge d'etanol a A2, segons la quantitat (annex 1)"],
        ["RD 842/2002, REBT", "Instal·lació elèctrica; cables de baixa emissió de fums"],
        ["RD 1027/2007, RITE", "Climatització i ventilació"],
        ["RD 105/2008 i Llei 8/2019 de residus de les Illes Balears", "Gestió de residus de construcció (annex 4)"],
        ["RD 1627/1997", "Seguretat i salut a les obres de construcció (annex 5)"],
        ["Reglament (UE) 305/2011", "Productes de construcció amb declaració de prestacions i marcatge CE"],
        ["Llei 8/2017 i Decret 110/2010 d'accessibilitat (Illes Balears)", "Itinerari accessible, segons el Projecte Bàsic"],
    ], amples=[6.2, 10.5], titol="Altres reglaments i disposicions")
