"""Capítol 8: Annexos."""
import pressupost as PR
from docbase import fmt, eur
from dades import tot, H


def _q(cod):
    return sum(l[-1] for l in tot()["amid"][cod])


def annexos(D, pem, pec):
    D.h("8. Annexos", 1)

    # ------------------------------------------------------------------ A1
    D.h("Annex 1. Hipòtesis de càlcul i dades pendents de confirmar", 2)
    D.p("El projecte s'ha redactat sense presa de dades a l'obra. Les hipòtesis següents s'han de confirmar abans de "
        "contractar o durant el replanteig. La taula indica per a cadascuna què passaria si no es complís.")
    D.taula(["Núm.", "Hipòtesi o dada", "Valor adoptat", "Conseqüència si no es confirma"], [
        ["H1", "Altura lliure sòl–forjat", f"{fmt(H)} m (< 3,90 m)", "Amb una altura entre 3,85 i 3,90 m tot continua "
         "sent vàlid. Si supera els 4,00 m, cal revisar la validesa de l'assaig EI i els volums d'A1 i dels magatzems."],
        ["H2", "Mur del pati no portant", "Bloc de formigó de 20 cm, sense càrrega del forjat", "Si és portant, la llinda "
         "s'ha de recalcular i s'ha d'apuntalar el forjat."],
        ["H3", "Quantitat d'etanol a A2", "A fixar amb l'usuari", "Si supera els límits d'exclusió de la ITC MIE APQ-1, cal "
         "tramitar l'emmagatzematge davant la Direcció General d'Indústria i fer l'estudi ATEX."],
        ["H4", "Configuració del nucli d'escala", "PE2 i P16 donen a espais sense ocupació del nucli", "Si P16 obre "
         "directament al recinte de l'escala, s'ha de comprovar amb la direcció facultativa que el V1 compta com a espai "
         "de circulació sense ocupació."],
        ["H5", "Assaig del fals sostre FT-3", "2 PPF 15 sobre F-530 @400, EI 120", "Si el fabricant exigeix una altra "
         "configuració, s'adoptarà aquesta i s'ajustarà el preu 05.03."],
        ["H6", "Resistència al foc dels murs existents", "EI 120 (projecte original)", "El trasdossat T4 cobreix A2 "
         "sigui quina sigui la del mur. A V2 s'han de comprovar els murs cap a l'aparcament."],
        ["H7", "Preus de referència", "Base CYPE (Espanya) i tarifa Placo 2025", "Als preus de Mallorca s'hi ha "
         "d'afegir el sobrecost insular, que es pot estimar entre un 5 i un 10 %. Vegeu el capítol 6."],
        ["H8", "Ubicació de les botelles de CO2", "Armari EI 120 fora d'A2", "Si no hi ha espai, cal habilitar un recinte "
         "específic i actualitzar la distribució."],
    ], amples=[1.1, 3.9, 4.2, 7.5], alinea="clll", size=8, titol="Hipòtesis i dades a confirmar")

    # ------------------------------------------------------------------ A2
    D.h("Annex 2. Pla de control de qualitat (envans i falsos sostres)", 2)
    D.p("Aquest pla segueix l'esquema de l'article 7 de la Part I del CTE (control de recepció, control d'execució i "
        "control de l'obra acabada) i el model simplificat de pla de control facilitat a l'assignatura. Només cobreix els "
        "capítols 04 i 05. La resta s'inclourà en la versió final del projecte.")
    D.h("Annex 2.1 Control de recepció de productes", 3)
    D.taula(["Producte", "Documentació exigida", "Comprovacions en la recepció", "Lot"], [
        ["Plaques de guix laminat (BA, PPM, PPF)", "DdP i marcatge CE (UNE-EN 520). Tipus A/H1/DF", "Marcatge de cada placa, "
         "gruix, vores i estat (sense cops ni humitat)", "Cada subministrament"],
        ["Perfils d'acer", "DdP i CE (UNE-EN 14195). Galvanitzat Z140", "Gruix ≥ 0,6 mm (peu de rei), secció i "
         "longituds", "Cada subministrament"],
        ["Llana mineral", "DdP i CE (UNE-EN 13162). Reacció A1", "Gruix i densitat de l'etiqueta", "Cada subministrament"],
        ["Pastes, cintes i cargols", "DdP (UNE-EN 13963 i 14566)", "Caducitat i tipus (hidròfuga i per a foc)", "Cada subministrament"],
        ["Sistemes EI (T3, T4, FT-3)", "Informe de classificació UNE-EN 13501-2 vigent, amb la configuració de l'obra", "Coincidència "
         "de placa, perfil, separació i altura amb l'assaig", "Abans de la primera comanda"],
        ["Segellats i collarins", "ETA/DEE i classificació EI", "Producte i dimensió adequats al pas", "Cada tipus"],
        ["Perfils UPN de la llinda", "Certificat 3.1 (UNE-EN 10204) S275JR", "Secció, longitud i imprimació", "Únic"],
    ], amples=[3.6, 4.5, 5.0, 3.6], size=8, titol="Control de recepció")
    D.h("Annex 2.2 Control d'execució", 3)
    D.taula(["Fase", "Comprovació", "Criteri d'acceptació", "Freqüència"], [
        ["Replanteig", "Posició d'envans, portes i passos", "± 10 mm", "100 % (punt d'aturada)"],
        ["Estructura", "Banda estanca, ancoratges, separació de muntants, doble muntant a brancals", "Segons plànols; "
         "≤ 410 mm", "1 per recinte"],
        ["Cambra", "Llana mineral contínua, reforços de càrregues, instal·lacions fixades", "Sense buits", "100 % abans de tancar (punt d'aturada)"],
        ["Plaques", "Capes, trencajunt, cargols i junta inferior", "Taula de toleràncies, apartat 2.2.9", "1 per cada 50 m² d'envà"],
        ["Elements EI", "Tipus de placa, juntes de coronació, segellats", "Igual que l'assaig", "100 % (reportatge fotogràfic)"],
        ["Fals sostre", "Penjades, nivell, junta perimetral, sense registres a FT-3", "± 2 mm/2 m; penjades segons tipus", "1 per recinte"],
        ["Llindes", "Recolzament, morter, massissat de brancals", "≥ 0,20 m per costat", "100 %"],
    ], amples=[2.4, 5.6, 4.6, 4.1], size=8, titol="Control d'execució")
    D.h("Annex 2.3 Control de l'obra acabada", 3)
    D.p("Al final s'ha de fer una inspecció visual de la planor i dels acabats (Q2, amb llum rasant), i comprovar que "
        "les trampilles i les portes EI funcionen. També s'ha d'entregar un dossier amb els informes de classificació, "
        "els certificats dels instal·ladors de segellats i un plànol «as built» dels passos d'instal·lacions de cada "
        "element EI. Aquesta documentació s'incorpora al Llibre de l'Edifici. Per a aquests capítols no es preveuen "
        "assaigs de laboratori. El cost del control (inspecció i documentació) forma part del capítol 15 del pressupost.")

    # ------------------------------------------------------------------ A3
    D.h("Annex 3. Instruccions d'ús i manteniment", 2)
    D.taula(["Element", "Ús", "Inspecció / manteniment", "Periodicitat"], [
        ["Envans T1–T3", "No fixar càrregues fora dels reforços ni de més de 30 kg per ancoratge", "Inspecció visual de "
         "fissures i cops; reparació amb pasta i, si cal, substitució de la placa", "Anual"],
        ["Envans EI (A1, A2, V1, V2) i segellats", "No fer forats nous sense segellar-los amb un sistema certificat",
         "Revisió de segellats i juntes intumescents; registre de les actuacions", "Anual i després de cada actuació"],
        ["Envans T2 i fals sostre FT-2 (S1)", "Ventilar després del rentat", "Comprovar taques i despreniments; "
         "renovar el segellat de sòcols i aixetes", "Semestral"],
        ["Falsos sostres FT-1/FT-2", "Accedir al plènum només per trampilles", "Revisió visual de juntes, taques i "
         "trampilles", "Anual"],
        ["Fals sostre FT-3 (A2, V1)", "Prohibit foradar-lo o penjar-hi res", "Inspecció per empresa especialitzada en "
         "protecció passiva", "Anual (amb la revisió del RIPCI)"],
        ["Pintura", "Neteja amb drap humit; sense dissolvents", "Repintat", "5–8 anys"],
        ["Llindes i buits", "—", "Revisió de fissures a l'entorn del buit", "Cada 5 anys"],
    ], amples=[3.7, 4.4, 5.6, 3.0], size=8, titol="Instruccions d'ús i manteniment")

    # ------------------------------------------------------------------ A4
    D.h("Annex 4. Gestió de residus dels capítols 04 i 05", 2)
    pl = (_q("04.01") + _q("04.02") + _q("04.03")) * 4.2 + _q("04.04") * 2.1 + (_q("05.01") + _q("05.02")) * 1.05 + _q("05.03") * 2.1
    lm = (_q("04.01") + _q("04.02") + _q("04.03")) * 1.05
    t_pl = pl * 0.05 * 12.5 / 1000
    t_met = (sum(_q(k) for k in ("04.01", "04.02", "04.03", "04.04")) * 3.8 * 0.62 + sum(_q(k) for k in ("05.01", "05.02", "05.03")) * 3.2 * 0.5) * 0.03 / 1000
    t_lm = lm * 0.05 * 0.065 * 40 / 1000
    t_bl = 2 * 2.6 * 0.20 * 1.25
    D.p("L'estudi de gestió de residus de tota l'obra (RD 105/2008) s'inclourà en la versió final. Per als capítols "
        "desenvolupats, els residus previstos es calculen a partir de l'amidament, amb un 5 % de retalls de placa i llana "
        "mineral i un 3 % de perfileria:")
    D.taula(["Residu", "Codi LER", "Quantitat estimada", "Destinació"], [
        ["Retalls de placa de guix laminat", "17 08 02", f"{fmt(t_pl)} t ({fmt(pl * 0.05, 0)} m²)", "Contenidor separat; reciclatge del guix"],
        ["Retalls de perfileria d'acer", "17 04 05", f"{fmt(t_met, 3)} t", "Gestor de ferralla"],
        ["Retalls de llana mineral", "17 06 04", f"{fmt(t_lm, 3)} t", "Gestor autoritzat"],
        ["Bloc de formigó dels buits B1 i B2", "17 01 01", f"{fmt(t_bl)} t ({fmt(2 * 2.6 * 0.2)} m³)", "Planta de valorització de RCD"],
        ["Embalatges (cartró, plàstic, palets)", "15 01 01 / 15 01 02 / 15 01 03", "Segons subministrament", "Retorn al proveïdor o recollida selectiva"],
    ], amples=[5, 3.3, 4, 4.4], size=8, titol="Residus dels capítols 04 i 05")
    D.p("El guix s'ha de separar de la resta de residus inerts des de l'origen, perquè barrejat impedeix el reciclatge "
        "dels àrids. Els fabricants de plaques tenen programes de recollida de retalls que convé aprofitar.")

    # ------------------------------------------------------------------ A5
    D.h("Annex 5. Seguretat i salut", 2)
    D.p(f"**Modalitat.** L'article 4 del RD 1627/1997 obliga a redactar un Estudi de Seguretat i Salut quan el pressupost "
        f"d'execució per contracta és igual o superior a 450.759,08 €. El pressupost d'aquesta obra és de {eur(pec)} "
        f"(IVA inclòs), de manera que cal un Estudi de Seguretat i Salut, no un estudi bàsic. L'estudi es lliurarà amb la "
        f"versió final del projecte, amb un pressupost propi (capítol 14). Aquí s'avancen els riscos específics dels "
        f"treballs desenvolupats.")
    D.taula(["Activitat", "Riscos principals", "Mesures preventives"], [
        ["Manipulació de plaques (25–35 kg)", "Sobreesforços, cops", "Manipulació entre dos operaris, carros "
         "portaplaques i elevador de plaques per al sostre"],
        ["Treball en altura (fins a 3,85 m)", "Caigudes a diferent nivell", "Bastides mòbils amb baranes (UNE-EN 1004) "
         "i plataformes; prohibit l'ús d'escales com a lloc de treball"],
        ["Tall de plaques i perfils", "Talls, pols, projecció de partícules", "Guants, ulleres, cúter amb fulla retràctil, "
         "aspiració en el tall amb serra"],
        ["Ancoratges al forjat", "Pols de sílice, soroll, vibracions", "Trepant amb aspiració, mascareta FFP2, protecció auditiva"],
        ["Llana mineral", "Irritació de pell i vies respiratòries", "Roba de màniga llarga, guants i mascareta FFP2"],
        ["Obertura de buits al mur", "Esfondrament, pols, soroll", "Apuntalament previ, tall humit amb disc, zona abalisada"],
        ["Treballs amb l'edifici en ús", "Interferència amb usuaris, evacuació", "Separació física de l'obra, manteniment del "
         "recorregut d'evacuació general i coordinació amb el Servei de Prevenció de la UIB"],
    ], amples=[3.7, 4.0, 9.0], size=8, titol="Riscos específics dels capítols 04 i 05")

    # ------------------------------------------------------------------ A6
    D.h("Annex 6. Programació dels treballs", 2)
    D.p("La programació general de 16 setmanes (4 mesos) del Projecte Bàsic es manté. Els capítols desenvolupats s'hi "
        "integren així, a partir dels rendiments de mà d'obra dels preus descompostos:")
    a = tot()["amid"]
    h_env = sum(sum(q for e, q in PR.P[k]["comp"] if e.startswith("mo")) * _q(k) for k in ("04.01", "04.02", "04.03", "04.04"))
    h_ft = sum(sum(q for e, q in PR.P[k]["comp"] if e.startswith("mo")) * _q(k) for k in ("05.01", "05.02", "05.03"))
    D.taula(["Activitat", "Hores (mà d'obra)", "Equip", "Durada", "Setmanes"], [
        ["Obertura dels buits B1 i B2", "≈ 21 h", "1 oficial + 1 peó + soldador", "3 dies", "2"],
        ["Envans T1–T4 (estructura, plaques i juntes)", f"{fmt(h_env, 0)} h", "3 parelles de muntadors", f"{fmt(h_env / (6 * 40), 1)} setm.", "4 a 8"],
        ["Segellats i passos EI", "—", "Empresa especialitzada", "1 setm.", "9 i 13"],
        ["Falsos sostres FT-1 a FT-3", f"{fmt(h_ft, 0)} h", "2 parelles de muntadors", f"{fmt(h_ft / (4 * 40), 1)} setm.", "9 a 12"],
        ["Juntes finals, trampilles i repassos", "—", "1 parella", "1 setm.", "13"],
    ], amples=[5.4, 2.6, 4.0, 2.2, 2.5], alinea="lrlcc", size=8, titol="Integració dels capítols 04 i 05 en el programa d'obra")
    D.p("El camí crític passa per les instal·lacions del plènum. Els falsos sostres no es poden tancar fins que les "
        "xarxes de ventilació, climatització i PCI estiguin provades, de manera que el seu inici depèn de l'acta de proves "
        "corresponent.")
