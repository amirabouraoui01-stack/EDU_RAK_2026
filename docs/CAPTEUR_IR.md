# Capteur VL53L4CD intégré

Le **VL53L4CDV0DH/1** de STMicroelectronics est soudé au recto du PCB, en U3. Son adresse I²C sur 7 bits est **0x29**. [Fiche technique ST](https://www.st.com/resource/en/datasheet/vl53l4cd.pdf)

| Broches U3 | Raccordement |
|---|---|
| 1 et 11 | AVDDVCSEL et AVDD sur PWR, environ 3,118 V |
| 2, 3, 4, 6 et 12 | Masse |
| 5 | XSHUT vers PB5, broche 30 du RAK3172. Rappel R16 de 10 kΩ |
| 7 | GPIO1 vers PA1, broche 6 du RAK3172. Rappel R17 de 10 kΩ |
| 8 | DNC laissé flottant |
| 9 | SDA vers PA11, broche 10 du RAK3172. Rappel R14 de 3,6 kΩ |
| 10 | SCL vers PA12, broche 9 du RAK3172. Rappel R15 de 3,6 kΩ |

Les rappels sont reliés à PWR. C23 (100 nF) et C24 (4,7 µF) découplent l’alimentation près du capteur. Le rail nominal se situe dans la plage AVDD spécifiée par ST (2,6 à 3,5 V). Vérifier sur prototype les fronts I²C, les creux du rail pendant les mesures et la détection à travers la fenêtre du boîtier.

Le capteur regarde du côté des composants. Positionner la carte et la fenêtre du boîtier de façon à dégager les deux ouvertures optiques et orienter le capteur vers la cible. [Guide ST pour la fenêtre optique et l’implantation](https://www.st.com/resource/en/datasheet/vl53l4cd.pdf)
