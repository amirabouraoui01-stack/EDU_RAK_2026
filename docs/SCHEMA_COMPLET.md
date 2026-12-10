# Schéma électrique retenu

[Accueil](../README.md) · [Projet KiCad](../VeillePorte/veilleporte_complet.kicad_pro) · [Schéma](../VeillePorte/veilleporte_complet.kicad_sch) · [PDF A2](../VeillePorte/veilleporte_complet.pdf)

Le seul schéma de conception actif est une page A2. Il réunit le BQ25570, le RAK3172, le capteur VL53L4CD intégré en I²C, l’antenne IFA 868 MHz, UART, SWD, reset, BOOT0 et le suivi du stockage.

U3 est raccordé au rail PWR et au RAK3172. Le schéma indique les liaisons I²C, l’interruption GPIO1 et la commande XSHUT.

## Antenne

AE1 utilise `VeillePorte_Antennes:IFA_868_CST_36x20_Accord868`. La broche 1 est sur `/RF_ANT`, relié à `/RF_SRC` par R12 de 0 Ω ; la broche 2 est sur GND. C6 et L1 conservent leurs empreintes 0603. J20 est supprimé. La variante 36 × 20 mm est réaccordée dans le modèle CST simplifié : S11 −32,29 dB à 868 MHz ; l’assemblage réel reste à valider.

## Vérifications actuelles

La netlist KiCad compte 47 composants et 44 groupes de connexions. L’ERC indique 0 erreur et 3 avertissements connus : symboles BQ25570 et RAK3172 différents de leurs copies de bibliothèque, et label local/global de même nom. Le DRC et la concordance schéma/PCB indiquent 0 violation et 0 connexion manquante.

- [Netlist finale](../VeillePorte/veilleporte_complet.net)
- [Rapport ERC final](../VeillePorte/erc_complet.json)
- [Vérification PCB actuelle](../VeillePorte/exports/verification_pcb.json)

Le PCB est routé ; la validation RF, le firmware et les essais physiques restent à réaliser.

