# État du projet VeillePorte

[Accueil](../README.md) · [Schéma final](SCHEMA_COMPLET.md)

| Élément | État retenu |
|---|---|
| Schéma | Une page KiCad A2 avec alimentation, RAK3172, capteur IR, interfaces et antenne |
| BQ25570 | Seuils calculés pour stockage 4 V max ; composants NC et C22 conservés |
| Capteur | VL53L4CD intégré à la carte, relié en I²C au RAK3172 |
| Antenne | IFA 36 × 20 mm réaccordée dans CST simplifié : S11 −32,29 dB à 868 MHz, creux 867,764 MHz, 98 658 cellules ; farfield exporté (directivité maximale échantillonnée 1,944 dBi). Géométrie reportée dans KiCad. Assemblage réel à valider. |
| ERC | 0 erreur, 3 avertissements connus |
| Netlist | 47 composants ; 44 groupes de connexions |
| PCB | Routage quatre couches terminé : 40 × 60 × 1,6 mm, 48 empreintes de composants au recto, trois fixations, 567 segments, 56 vias dont 11 GND ; perçage minimum 0,3 mm. Plan GND In2.Cu. DRC et concordance schéma/PCB : 0 erreur, 0 avertissement, 0 connexion manquante. Pastilles de fils solaires sur J10, connecteurs latéraux, J24 U.FL et réseau d’adaptation RF, C22 DNP. Vues et STEP dans `../VeillePorte/exports/`. Accord RF sur le nouvel empilage et boîtier à revalider. |
| Firmware et LoRaWAN | À développer et tester |
| Boîtier et panneau | Panneau solaire environ 50 × 50 mm ; géométrie et matériaux à intégrer |
| Mesures physiques | Non réalisées ; consommation, autonomie, portée et détection restent à valider |

Les courbes S11 et farfield actuelles sont dans `../VeillePorte/exports/radio/`. Les résultats anciens restent archivés. Le gain réalisé, le rendement, l’empilage réel et le boîtier ne sont pas validés par ce modèle simplifié.

Les trois avertissements ERC connus portent sur les symboles BQ25570 et RAK3172 différents des copies en bibliothèque, et les labels locaux/globaux de même nom. Aucun n’est masqué. Voir le [rapport ERC](../VeillePorte/erc_complet.json) et le [rapport de vérification](../VeillePorte/exports/verification_pcb.json).




