# Réglage de l’antenne à 868 MHz

[Accueil](../README.md) · [Modèle CST](../VeillePorte/cst/veilleporte_868_36x20_accord868.cst) · [Empreinte](EMPREINTE_ANTENNE.md)

La variante simplement élargie n’était pas accordée : son S11 recalculé à 868 MHz était d’environ **−0,07 dB**. Le méandre a donc été redessiné, puis simulé avant d’être reporté dans KiCad. La zone réservée reste **36 × 20 mm**, avec 2 mm de marge latérale. Les contacts RF/GND et le routage électrique sont conservés.

| Étape | Résultat |
|---|---|
| Élargissement sans réglage | S11 ≈ −0,07 dB à 868 MHz ; creux vers 718 MHz et 1 109 MHz |
| Premier raccourcissement | Creux à 837,45 MHz |
| Réglage intermédiaire | S11 ≈ −20,45 dB à 868 MHz ; creux à 870,14 MHz |
| Réglage sur premier maillage | S11 ≈ −33,48 dB à 868 MHz ; 92 340 cellules |
| Contrôle affiné puis dernière correction | **S11 ≈ −32,29 dB à 868 MHz**, creux à **867,764 MHz**, **98 658 cellules** |

Le réglage final utilise `x_inner = x_last = 15,855 mm`, `x_right = 36,5 mm`, `cap_x = 26,155 mm` et `x_feed = 9 mm` dans le repère CST. La largeur de piste principale est 1 mm, celle du retour 0,5 mm. La conversion vers le PCB conserve les points d’entrée et de court-circuit. Le générateur lit les 13 rectangles de cuivre du VBA CST et refuse un export S11 insuffisant à 868 MHz.

Le premier essai de raffinement a dépassé la limite de licence : il n’a pas de S11 valide. Le contrôle fin a utilisé une bande plus étroite (750–986 MHz) et les paramètres de maillage 14/18 pour rester sous 100 000 cellules. La fenêtre spectrale et le maillage ont changé ensemble ; ce contrôle ne constitue pas une étude complète de convergence.

![S11 simulé avant et après accord](../VeillePorte/exports/radio/s11_868.png)

## Rayonnement à 868 MHz

L’export CST décrit la **directivité** : maximum échantillonné **1,944 dBi**. Le diagramme et ses coupes sont tracés depuis les données angulaires CST, sans modèle de rayonnement inventé. Ils ne donnent ni le rendement ni le gain réalisé de l’assemblage.

![Directivité simulée à 868 MHz](../VeillePorte/exports/radio/farfield_868.png)

- [S11 complexe brut](../VeillePorte/exports/radio/s11_complexe_868.txt)
- [Farfield brut](../VeillePorte/exports/radio/farfield_868.txt)
- [Mesures et impédance](../VeillePorte/exports/radio/mesures_radio.json)
- [Configuration et empreintes des fichiers](../VeillePorte/exports/radio/calcul_cst.json)
- [Historique des essais](../archives/accord_RF_2026-11-30/comparaison_essais.json)

## Limites du modèle

La simulation est celle d’une carte simplifiée 40 × 60 × 1,6 mm : FR4 supposé εr = 4,3, tan δ = 0,02, métal PEC, masses de référence sur les faces externes et port discret 50 Ω. Elle ne contient pas l’empilage quatre couches avec plan In2.Cu, la ligne RF réelle, les composants, le panneau solaire, les fils ni le boîtier. Le S11 du modèle ne valide pas ces éléments : le prototype doit être mesuré au VNA et l’intégration réelle simulée avant fabrication en série.
