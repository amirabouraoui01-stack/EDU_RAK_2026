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
| In1.Cu | Plan GND étendu, avec des pistes de signal et un dégagement sous le radiateur |
| In2.Cu | Plan GND, sans piste de signal |
| B.Cu | Liaisons et raccords |

Le routage comporte 499 segments et 61 vias, dont 16 GND. Tous les perçages de vias sont d’au moins 0,30 mm. Les vias GND relient les remplissages externes et internes.

Les 48 empreintes du schéma sont placées au recto. Les trois trous de fixation sont des empreintes mécaniques. Le VL53L4CDV0DH/1 (U3) est soudé au recto et relié directement en I²C au RAK3172. Les références des composants figurent sur la sérigraphie du recto. J10 fournit les deux pastilles traversantes pour souder les fils solaires.

### Liaison RF et adaptation

La sortie RF du RAK3172 (broche 12) passe par R13 (0 Ω, 0603). Le connecteur J24 Hirose U.FL-R-SMT-1 et le condensateur C6 se raccordent au nœud RF_SRC. La rotation de J24 rapproche sa pastille centrale du réseau RF. C6, R12 et L1 sont alignés par leurs pastilles RF. R12 (0 Ω, 0603) relie ce nœud à l’antenne IFA AE1. C6 et L1 sont des emplacements d’adaptation en dérivation vers GND, laissés non montés pour la mise au point. Retirer R12 pour tester le module ou une antenne externe via J24 en isolant l’IFA. C22 reste non monté. Les 33 résistances et condensateurs ont une empreinte 0603. La référence de C10 (100 µF, faible ESR) reste à confirmer dans ce format.

La ligne principale sur F.Cu utilise 0,35 mm de largeur et un écart nominal de 0,20 mm au cuivre latéral, avec le plan GND de In1.Cu à 0,20 mm sous F.Cu. Le calcul coplanaire nominal donne environ 51 Ω pour un FR4 à εr = 4,3 hors cuivre épais et masque. Le tracé mis à jour reste à valider. Les transitions vers les pastilles et l’IFA sont plus étroites. Spécifier 50 Ω au fabricant et vérifier l’adaptation au VNA sur le prototype.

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
