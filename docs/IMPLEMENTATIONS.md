# Guide d'implémentation des algorithmes

Ce document liste les ressources pour implémenter les algorithmes de cryptographie légère.

## Ressources générales

### Bibliothèques Python

1. **PyCryptodome** (`pycryptodome`)
   - Documentation: https://www.pycryptodome.org/
   - Supporte: AES, plusieurs primitives
   - Installation: `pip install pycryptodome`

2. **cryptography** (Python)
   - Documentation: https://cryptography.io/
   - Supporte: AES, primitives de base
   - Installation: `pip install cryptography`

## Algorithmes spécifiques

### 1. ASCON (Standard NIST 2023)

**Ressources:**
- Site officiel: https://ascon.iaik.tugraz.at/
- Spécification NIST: https://csrc.nist.gov/publications/detail/sp/800-38d/final
- Implémentation Python: Chercher `ascon-python` sur GitHub

**Implémentation recommandée:**
```bash
# Si disponible via pip
pip install ascon-python

# Ou cloner depuis GitHub
git clone https://github.com/meichlseder/ascon-python.git
```

### 2. PRESENT

**Ressources:**
- Spécification: ISO/IEC 29192-2
- Paper original: "PRESENT: An Ultra-Lightweight Block Cipher"
- Implémentations: Chercher "PRESENT cipher python" sur GitHub

**Implémentation:**
- Peut être implémenté manuellement (relativement simple)
- Ou utiliser une bibliothèque existante

### 3. Trivium

**Ressources:**
- eSTREAM portfolio: https://www.ecrypt.eu.org/stream/
- Spécification: eSTREAM Phase 3
- Implémentations: Plusieurs disponibles sur GitHub

**Implémentation:**
- Stream cipher simple (3 registres)
- Plusieurs implémentations Python disponibles

### 4. Grain

**Ressources:**
- eSTREAM portfolio
- Paper: "Grain: A Stream Cipher for Constrained Environments"
- GitHub: Chercher "Grain cipher python"

### 5. MICKEY

**Ressources:**
- eSTREAM portfolio
- Spécification: eSTREAM Phase 3
- GitHub: Chercher "MICKEY cipher python"

### 6. SPECK / SIMON

**Ressources:**
- Papers originaux: "The SIMON and SPECK Families of Lightweight Block Ciphers"
- GitHub: Plusieurs implémentations disponibles
- Chercher "SIMON SPECK cipher python"

### 7. CHASKEY

**Ressources:**
- Paper: "Chaskey: An Efficient MAC Algorithm for 32-bit Microcontrollers"
- GitHub: Chercher "Chaskey MAC python"

### 8. PHOTON / SPONGENT

**Ressources:**
- Papers originaux disponibles
- GitHub: Chercher "PHOTON hash python" ou "SPONGENT hash python"

## Stratégie d'implémentation

### Option 1: Utiliser des bibliothèques existantes

1. Rechercher sur GitHub/PyPI
2. Tester la bibliothèque
3. Créer un wrapper dans `src/algorithms/`

### Option 2: Implémenter depuis la spécification

1. Lire la spécification officielle
2. Implémenter selon le template (`algorithm_template.py`)
3. Tester avec les vecteurs de test officiels (KAT)

### Option 3: Adapter du code C/C++

1. Trouver une implémentation C/C++ de référence
2. Utiliser ctypes ou créer un binding Python
3. Ou réécrire en Python pur

## Vecteurs de test (KAT)

Pour valider les implémentations, utiliser les vecteurs de test officiels:

- **NIST**: https://csrc.nist.gov/projects/lightweight-cryptography
- **eSTREAM**: https://www.ecrypt.eu.org/stream/testvectors/
- **CAESAR**: Pour les algorithmes AEAD

## Exemple d'intégration

Voir `src/algorithms/ascon_example.py` pour un exemple de structure.

## Checklist d'implémentation

Pour chaque algorithme:

- [ ] Trouver/implémenter l'algorithme
- [ ] Créer le fichier dans `src/algorithms/`
- [ ] Implémenter `encrypt()` et `decrypt()`
- [ ] Créer `get_<algo>_functions()`
- [ ] Tester avec des vecteurs de test (KAT)
- [ ] Intégrer dans `benchmark.py`
- [ ] Vérifier les résultats du benchmark
- [ ] Documenter les paramètres spécifiques

## Notes importantes

1. **Sécurité**: Utiliser des implémentations validées/testées
2. **Performance**: Les implémentations Python peuvent être plus lentes que C/C++
3. **Compatibilité**: Vérifier la compatibilité Python 3.8+
4. **Licences**: Vérifier les licences des bibliothèques utilisées

## Ressources additionnelles

- **NIST Lightweight Cryptography**: https://csrc.nist.gov/projects/lightweight-cryptography
- **eSTREAM**: https://www.ecrypt.eu.org/stream/
- **CAESAR**: https://competitions.cr.yp.to/caesar.html
- **CryptoLUX**: Groupe de recherche sur la cryptographie légère

