# Antenne accordée à 868 MHz — modèle CST courant

Ouvrir **veilleporte_868_36x20_accord868.cst**. Le dossier du même nom conserve les résultats locaux associés. Le fichier `.vba.txt` est la géométrie exacte utilisée.

- S11 à 868 MHz : **−32,29 dB** ; minimum : **867,764 MHz**, −32,71 dB.
- Impédance à 868 MHz : **48,12 + j1,46 Ω**.
- Maillage : **98 658 cellules**, critère d’énergie configuré à −40 dB, bande 750–986 MHz.
- Directivité maximale échantillonnée : **1,944 dBi**, moniteur farfield à 868 MHz.

[Courbe S11](../exports/radio/s11_868.png) · [Farfield](../exports/radio/farfield_868.png) · [Données brutes et paramètres du calcul](../exports/radio/)

Le réglage raccourcit les branches hautes du méandre tout en gardant la zone 36 × 20 mm et les contacts RF/GND. Les résultats de l’ancienne variante élargie non accordée sont dans `../../archives/antenne_36x20_avant_accord/` ; les essais successifs sont documentés dans `../../archives/accord_RF_2026-11-30/`.

Le modèle est une carte simplifiée 40 × 60 × 1,6 mm, FR4 εr = 4,3 et tan δ = 0,02, conducteurs PEC, masses de référence sur les faces externes et port discret 50 Ω. L’empilage quatre couches, la ligne RF réelle, les composants, les fils, le panneau et le boîtier ne sont pas représentés. La directivité ne donne pas le gain réalisé. Mesurer le prototype et reprendre ces éléments avant validation de fabrication.
