# Empreinte de l’antenne accordée à 868 MHz

L’empreinte active est [IFA_868_CST_36x20_Accord868](../VeillePorte/footprints/VeillePorte_Antennes.pretty/IFA_868_CST_36x20_Accord868.kicad_mod), affectée à AE1.

Elle provient directement des 13 rectangles du [VBA CST accordé](../VeillePorte/cst/veilleporte_868_36x20_accord868.vba.txt). Le [générateur](../tools/generer_antenne_accordee.py) contrôle un export S11 réel avant de convertir les coordonnées en cuivre KiCad. Le [rapport](accord_antenne_868.json) conserve les paramètres et les rectangles.

La broche 1 est sur `/RF_ANT`, relié au RAK par R12 de 0 Ω. La broche 2 est sur GND ; la branche de court-circuit IFA touche sa pastille. Le groupe 1/2 est un net tie intentionnel. Les contacts sont conservés à leurs positions initiales, comme les empreintes d’adaptation RF 0603 de R12, C6 et L1.

Zone réservée : **36 × 20 mm**, de x = 138 à 174 mm sur une carte de 40 mm de large. Le cuivre de la version accordée occupe **32,5 × 18,5 mm**. Le substrat reste sous les pistes ; les plans de cuivre sont exclus sous le radiateur sur les quatre couches.

Le PCB passe le DRC et la concordance schéma/PCB sans violation ni connexion manquante. L’accord CST simplifié donne **−32,29 dB à 868 MHz**, creux à **867,764 MHz** sur un maillage de **98 658 cellules**. L’empilage réel, la ligne RF, le panneau et le boîtier restent à intégrer puis à mesurer au prototype.
