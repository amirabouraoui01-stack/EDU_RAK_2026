# Historique de VeillePorte

## 2026-12-09 — Version finale du PCB

- Assemblage de tous les composants au recto sur le PCB quatre couches de 40 × 60 mm.
- Trois fixations M2 avec perçages non métallisés de 2,2 mm.
- ROK3 à 511 kΩ et hystérésis VBAT_OK calculée à 147 mV.
- Vues recto-verso et modèles STEP à jour. KiCad confirme zéro violation, zéro connexion manquante et zéro écart entre le schéma et le PCB.


## 2026-11-30 — Accord CST à 868 MHz et report KiCad

- Diagnostic de la variante élargie : S11 voisin de −0,07 dB à 868 MHz.
- Raccourcissement des branches hautes et réglage du retour ; contacts RF/GND et zone 36 × 20 mm conservés.
- Résultat final : S11 −32,29 dB à 868 MHz, minimum 867,764 MHz ; maillage 98 658 cellules sous la limite de licence.
- Géométrie CST reportée dans l’empreinte KiCad, DRC et parité sans violation ni connexion manquante.
- S11 complexe, farfield, figures, page d’accueil GitHub, vues 3D et STEP actualisés.
- Ancienne variante et essais archivés. Validation du PCB réel et du boîtier encore nécessaire.

## 2026-11-30 — Zone antenne 36 × 20 mm

- Sauvegarde avant modification ; cuivre élargi à 33,5 × 18,5 mm, contacts RF et GND conservés.
- Nouveau modèle CST 40 × 60 × 1,6 mm généré ; accord RF non encore simulé.
- DRC et parité schéma/PCB : aucune violation ni connexion manquante ; vues et STEP actualisés.

## 2026-10-28 — PCB quatre couches routé

- Sauvegarde du projet avant reprise dans `archives/2026-10-28_avant_reprise_40x60.zip`.
- PCB 40 × 60 × 1,6 mm ; zone antenne 30 × 20 mm, court-circuit IFA et exclusion de cuivre corrigés.
- Plan GND In2.Cu, 19 vias GND, perçages des vias ≥ 0,3 mm ; RF 0603 et C22 non monté conservés.
- Pastilles de fils solaires sur J10 et connecteurs latéraux.
- Routage connecté : 427 segments, 55 vias ; DRC et parité schéma/PCB sans violation ni connexion manquante.
- Export STEP, vues 3D, audit des pistes, PDF et netlist actualisés. Accord radio à revalider sur l’épaisseur de 1,6 mm et dans le boîtier.

Version retenue du projet VeillePorte :

- Schéma KiCad A2 unique, netlist et rapport ERC à jour.
- Antenne IFA 868 MHz issue de l’étude CST reliée à RF et à la masse dans le schéma.
- BQ25570 configuré pour stockage supercondensateur 4 V maximum ; NC et C22 sont conservés.
- Module VL53L4CD Pololu 3692 relié par J23.
- PCB, firmware, farfield exporté et validations physiques restent à réaliser.

L’historique des modifications antérieures est conservé dans l’historique Git.


- PCB KiCad créé depuis le schéma complet ; empreinte d’antenne CST AE1 importée. Placement et routage restant à faire.

- PCB : contour Edge.Cuts arrondi 60 x 70 mm, empilement cuivre 4 couches ; DRC sans erreur de contour.

- Implantation du PCB : RAK3172 au centre, connecteurs en périphérie, dégagement d’antenne maintenu ; aucun routage effectué.
