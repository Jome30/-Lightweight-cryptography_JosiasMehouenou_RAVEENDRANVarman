# Guide d'utilisation - Benchmark Cryptographie Légère

## Vue d'ensemble

Ce projet permet de benchmarker différents algorithmes de cryptographie légère dans un environnement dockerisé, avec un focus sur le cas d'usage de sécurisation des données de capteur ultrason en contexte automobile.

## Installation

### Prérequis

- **Docker** et **Docker Compose** (pour l'environnement dockerisé)
- **Python 3.8+** (pour développement local)
- **Git** (optionnel, pour versioning)

### Installation des dépendances

```bash
# Avec Docker (recommandé)
docker-compose build

# Ou localement
pip install -r requirements.txt
```

## Structure du projet

```
Crypto/
├── README.md                 # Documentation principale
├── docker-compose.yml        # Configuration Docker
├── Dockerfile                # Image Docker
├── requirements.txt          # Dépendances Python
├── config.json              # Configuration du benchmark
├── docs/                    # Documentation
│   ├── etat_de_lart.md      # État de l'art
│   └── GUIDE_UTILISATION.md # Ce fichier
├── src/
│   ├── algorithms/          # Implémentations des algorithmes
│   ├── benchmark/           # Code de benchmark
│   └── test_scenario/       # Scénarios de test
├── scripts/                 # Scripts utilitaires
├── results/                 # Résultats des benchmarks
└── data/                    # Données de test
```

## Utilisation

### 1. Lancer le benchmark avec Docker

```bash
# Construire et lancer
docker-compose up --build

# Ou en arrière-plan
docker-compose up -d --build
```

### 2. Lancer le benchmark localement

```bash
python src/benchmark/benchmark.py
```

### 3. Analyser les résultats

```bash
python scripts/analyze_results.py
```

Les graphiques seront générés dans le dossier `results/`.

## Ajouter un nouvel algorithme

### Étape 1: Créer le fichier d'implémentation

Copier le template et créer un nouveau fichier dans `src/algorithms/`:

```bash
cp src/algorithms/algorithm_template.py src/algorithms/mon_algo.py
```

### Étape 2: Implémenter les fonctions

Éditer `src/algorithms/mon_algo.py` et implémenter:

- `mon_algo_encrypt(key, plaintext, **kwargs)` → bytes
- `mon_algo_decrypt(key, ciphertext, **kwargs)` → bytes
- `get_mon_algo_functions()` → dict avec 'encrypt' et 'decrypt'

### Étape 3: Intégrer dans le benchmark

Modifier `src/benchmark/benchmark.py`:

```python
from algorithms.mon_algo import get_mon_algo_functions

# Dans la fonction main():
algorithms = {
    'Mon Algorithme': get_mon_algo_functions(),
    # ... autres algorithmes
}
```

### Étape 4: Tester

```bash
python src/benchmark/benchmark.py
```

## Configuration

Le fichier `config.json` permet de configurer:

- **benchmark**: Nombre d'itérations, tailles de données, formats de sortie
- **algorithms**: Algorithmes activés, tailles de clés
- **test_scenario**: Type de scénario, nombre de trames
- **docker**: Configuration Docker

## Scénario de test: Capteur ultrason

Le scénario simule la sécurisation des données d'un capteur ultrason dans un contexte automobile:

- **Format de trame**: 10 bytes (ID + timestamp + distance + status)
- **Protection**: Chiffrement + authentification (AEAD)
- **Contexte**: Bus CAN/LIN/SENT

### Générer des données de test

```python
from src.test_scenario.ultrasonic_sensor import UltrasonicSensorScenario

scenario = UltrasonicSensorScenario()
frame = scenario.generate_sensor_frame(distance=150.5)
dataset = scenario.generate_test_dataset(num_frames=1000)
```

## Critères de benchmark

Les métriques collectées incluent:

1. **Temps d'exécution**: Chiffrement et déchiffrement (moyenne, min, max, écart-type)
2. **Débit**: Bits/seconde (Mbps)
3. **Consommation mémoire**: RAM utilisée (MB)
4. **Overhead**: Taille chiffrée vs taille originale (%)
5. **Intégrité**: Vérification que déchiffrement = données originales

## Résultats

Les résultats sont sauvegardés dans `results/`:

- **JSON**: `benchmark_results_YYYYMMDD_HHMMSS.json` (données complètes)
- **CSV**: `benchmark_results_YYYYMMDD_HHMMSS.csv` (tableau)
- **Graphiques**: PNG avec visualisations

### Formats de sortie

- Comparaison des temps de chiffrement
- Comparaison des débits
- Mémoire vs Performance (scatter plot)
- Comparaison de l'overhead

## Dépannage

### Erreur: "Aucun algorithme configuré"

➡️ Ajouter des implémentations dans `src/algorithms/` et les intégrer dans `benchmark.py`

### Erreur Docker: "Cannot connect to Docker daemon"

➡️ Vérifier que Docker est démarré: `docker ps`

### Erreur: Module non trouvé

➡️ Installer les dépendances: `pip install -r requirements.txt`

## Prochaines étapes

1. **Implémenter les algorithmes**: Ajouter les vraies implémentations (voir `docs/IMPLEMENTATIONS.md`)
2. **Benchmark embarqué**: Adapter pour Raspberry Pi ou autre plateforme
3. **Analyse approfondie**: Ajouter d'autres métriques (consommation énergétique, etc.)
4. **Sélection Top 5**: Analyser les résultats et sélectionner les 5 meilleurs algorithmes

## Support

Pour toute question ou problème, consulter:
- La documentation dans `docs/`
- Les commentaires dans le code source
- Les références dans `docs/etat_de_lart.md`

