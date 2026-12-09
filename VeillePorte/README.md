# Projet KiCad courant — VeillePorte

Ouvrir **veilleporte_complet.kicad_pro** pour le schéma et le PCB quatre couches **40 × 60 × 1,6 mm**. L’épaisseur reprend le projet de Dorian DIANA. Les versions précédentes sont conservées dans `../archives/`.

## Antenne réaccordée à 868 MHz

L’empreinte active est **IFA_868_CST_36x20_Accord868**. Elle est générée depuis les 13 rectangles de la géométrie CST calculée. Les branches hautes ont été raccourcies : l’extension uniforme précédente n’était pas accordée.

- Zone réservée : **36 × 20 mm**, 2 mm de marge latérale, sans plan de cuivre sous le radiateur sur les quatre couches ; FR4 conservé.
- Encombrement du cuivre accordé : **32,5 × 18,5 mm** ; contacts RF et GND à leur emplacement initial.
- **S11 simulé à 868 MHz : −32,29 dB**, creux à **867,764 MHz**, −32,71 dB.
- Impédance simulée : **48,12 + j1,46 Ω** ; maillage final **98 658 cellules**.
- Directivité maximale échantillonnée : **1,944 dBi**.
- Modèle actif : `cst/veilleporte_868_36x20_accord868.cst`, accompagné de son dossier de résultats local et du VBA géométrique.

Les données brutes et figures sont dans [exports/radio](exports/radio/). L’accord est celui du **modèle CST simplifié** (FR4, masses externes et port discret 50 Ω). Il ne valide pas l’empilage quatre couches, la ligne RF du PCB, le boîtier ni l’assemblage réel. La directivité n’est pas le gain réalisé ; le prototype doit être mesuré au VNA.

## Couches et composants

| Couche | Utilisation |
|---|---|
| F.Cu | Tous les composants, alimentations, trajet RF et raccords aux vias |
| In1.Cu | Signaux, dont ceux du RAK3172 |
| In2.Cu | Plan GND, sans piste de signal |
| B.Cu | Liaisons et raccords |

Le routage comporte 454 segments et 52 vias, dont 11 GND. Tous les perçages de vias sont d’au moins 0,30 mm. Les remplissages GND externes rejoignent le plan In2.Cu par les vias de masse.

Les 47 empreintes du schéma sont placées au recto. Les trois trous de fixation sont des empreintes mécaniques. Le module VL53L4CD Pololu 3692 reste externe, raccordé à J23. Les connecteurs sont disposés sur les côtés. J10 fournit les deux pastilles traversantes pour souder les fils solaires.

R12, C6 et L1 conservent leurs empreintes RF 0603 ; R12 vaut 0 Ω, C6/L1 sont non montés. **C22 reste non monté**. La branche de court-circuit IFA touche sa pastille GND, avec net tie 1/2 intentionnel.

### Fixations

Trois trous non métallisés de Ø 2,2 mm pour vis M2. Les centres sont mesurés depuis le coin supérieur gauche du PCB en vue de dessus, avec Y vers le bas.

| Trou | X (mm) | Y (mm) |
|---|---:|---:|
| H1 | 7,60 | 27,60 |
| H2 | 32,80 | 25,20 |
| H3 | 20,00 | 57,40 |

Les trois centres sont hors de la zone réservée à l’antenne. Prévoir des têtes ou entretoises de diamètre maximal 4,4 mm à ces emplacements.

## Vérifications et fichiers

- `pcb_drc.json` : **0 violation, 0 connexion manquante, 0 écart schéma/PCB**.
- `erc_complet.json` : **0 erreur et 3 avertissements connus**, conservés visibles.
- `exports/audit_pistes.csv` : audit de chaque segment.
- `exports/verification_pcb.json` : dimensions, vias, DNP et empreintes.
- `exports/radio/calcul_cst.json` : configuration, mesures et empreintes SHA-256 des données radio.

[Vue 3D](exports/vue_3d.png) · [Dessus](exports/vue_dessus.png) · [Dessous](exports/vue_dessous.png) · [STEP](exports/veilleporte.step)

[Schéma PDF](veilleporte_complet.pdf) · [Netlist](veilleporte_complet.net) · [S11](exports/radio/s11_868.png) · [Farfield](exports/radio/farfield_868.png)

Les bibliothèques `footprints/`, `3dmodels/`, `VeillePorte.kicad_sym`, `fp-lib-table` et `sym-lib-table` sont nécessaires. Le générateur courant est `../tools/generer_antenne_accordee.py` ; il contrôle l’accord des données S11 fournies avant d’écrire l’empreinte.
