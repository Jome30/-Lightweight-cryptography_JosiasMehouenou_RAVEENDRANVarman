# Lightweight Cryptography Benchmark

Projet réalisé par **Raveendran Varman** et **Mehouenou Josias**  
Supervisé par **Zequan Huang**  
ESIEA - Campus de Paris

## Objectifs

1. **État de l'art** : Réaliser un état de l'art de la cryptographie légère en décrivant les implémentations existantes et les algorithmes utilisés
2. **Benchmark Docker** : Faire un benchmark des implémentations existantes dans un environnement dockerisé
3. **Benchmark embarqué** : Si possible, faire un benchmark sur un environnement embarqué (Raspberry Pi, etc.)

## Contexte

La cryptographie légère est conçue pour fonctionner sur des dispositifs embarqués aux ressources limitées (capteurs IoT, microcontrôleurs, étiquettes RFID), où les contraintes de puissance de calcul, de mémoire et d'énergie sont critiques.

En 2023, le NIST a sélectionné **ASCON** comme standard de référence pour la cryptographie légère.

## Cas d'usage : Sécurisation des données de capteur ultrason

Le projet se concentre sur la sécurisation des données transmises par un capteur ultrason dans un contexte automobile, où l'intégrité des données est critique pour la sécurité (ex: systèmes d'assistance à la conduite).

### Scénario
- **Source** : Capteur ultrason (mesure de distance)
- **Destination** : Calculateur (ECU) via bus CAN/LIN/SENT
- **Protection** : Chiffrement + authentification (AEAD) pour garantir l'intégrité et l'authenticité des données

## Algorithmes à comparer

### Sélection initiale (~10 algorithmes)
1. **ASCON** - Standard NIST 2023 (AEAD)
2. **PRESENT** - Cipher à bloc ultra-léger
3. **Trivium** - Stream cipher
4. **Grain** (v1/128) - Stream cipher
5. **MICKEY** (2.0) - Stream cipher
6. **SPECK** - Cipher à bloc
7. **SIMON** - Cipher à bloc
8. **CHASKEY** - MAC léger
9. **PHOTON** - Hash léger
10. **SPONGENT** - Hash léger

### Top 5 à sélectionner
Après analyse des critères (sécurité, performance, empreinte mémoire, consommation énergétique), les 5 meilleurs algorithmes seront sélectionnés pour le benchmark final.

## Structure du projet

```
Crypto/
├── README.md
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
├── docs/
│   └── etat_de_lart.md
├── src/
│   ├── algorithms/
│   │   └── (implémentations/adaptateurs)
│   ├── benchmark/
│   │   ├── benchmark.py
│   │   └── metrics.py
│   └── test_scenario/
│       └── ultrasonic_sensor.py
├── scripts/
│   ├── run_benchmark.sh
│   └── analyze_results.py
└── results/
    └── (résultats des benchmarks)
```

## Installation et utilisation

### Prérequis
- Docker et Docker Compose
- Python 3.8+ (pour développement local)

### Lancement du benchmark

```bash
# Construire et lancer le conteneur
docker-compose up --build

# Ou exécuter localement
python src/benchmark/benchmark.py
```

## Critères de benchmark

- **Temps d'exécution** : Chiffrement/déchiffrement
- **Consommation mémoire** : RAM utilisée
- **Taille du code** : Empreinte binaire
- **Débit** : Bits/seconde
- **Latence** : Temps de traitement par trame
- **Sécurité** : Niveau de sécurité garanti

## Résultats

Les résultats seront disponibles dans le dossier `results/` après exécution du benchmark.

