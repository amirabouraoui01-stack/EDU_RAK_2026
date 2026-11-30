# Modèle CST courant — antenne 36 × 20 mm

Ouvrir **veilleporte_868_36x20_1p6.cst**. Carte simplifiée : 40 × 60 mm, FR4 1,6 mm. La zone d’antenne est centrée avec 2 mm de marge latérale.

- `.cst` : modèle natif à ouvrir.
- `.vba.txt` : géométrie.
- `.bas` : macro de reconstruction.
- `veilleporte_868_36x20_1p6/` : données associées, à conserver avec le modèle.

**Variante non encore simulée : aucun S11 ni farfield nouveau.** L’empilage quatre couches et le boîtier restent à intégrer avant validation radio.

Les [anciens fichiers et résultats 30 × 20 mm](../../archives/reference_antenne_30x20/README.md) sont archivés, avec leur modèle d’origine. Leur S11 ne valide pas cette variante. Le script courant de génération est `../../tools/adapter_antenne_36x20.py`.
