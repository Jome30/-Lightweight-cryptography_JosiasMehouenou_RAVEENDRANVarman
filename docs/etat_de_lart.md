# État de l'art - Cryptographie Légère

## Introduction

La cryptographie légère est une spécialité de la cryptographie conçue pour fonctionner sur des dispositifs embarqués aux ressources limitées, tels que les capteurs IoT, les microcontrôleurs ou les étiquettes RFID, où les contraintes de puissance de calcul, de mémoire et d'énergie sont critiques.

## Standardisation NIST

En 2019, le NIST (National Institute of Standards and Technology) a lancé un processus de standardisation pour identifier des algorithmes de cryptographie légère adaptés aux environnements contraints. Après plusieurs tours d'évaluation, dix algorithmes ont été retenus en tant que finalistes. 

**ASCON** a été officiellement sélectionné comme standard de référence en 2023, en raison de son excellent compromis entre sécurité, performance et flexibilité.

## Classification des algorithmes

### Par type

1. **Ciphers à bloc** : PRESENT, SPECK, SIMON
2. **Stream ciphers** : Trivium, Grain, MICKEY
3. **Fonctions de hachage** : PHOTON, SPONGENT
4. **AEAD (Authenticated Encryption with Associated Data)** : ASCON, CHASKEY

### Par domaine d'application

- **RFID** : PRESENT, Grain, MICKEY
- **IoT** : ASCON, SPECK, SIMON
- **Capteurs embarqués** : Tous, selon les contraintes spécifiques

## Algorithmes sélectionnés pour comparaison

### 1. ASCON
- **Type** : AEAD (Authenticated Encryption)
- **Standard** : NIST Lightweight Cryptography Standard (2023)
- **Caractéristiques** : 
  - Clé 128 bits
  - Excellent compromis sécurité/performance
  - Supporte plusieurs modes (AEAD, hash, MAC)

### 2. PRESENT
- **Type** : Block cipher
- **Taille de bloc** : 64 bits
- **Taille de clé** : 80 ou 128 bits
- **Caractéristiques** : 
  - Ultra-compact pour hardware
  - ISO/IEC 29192-2 standard

### 3. Trivium
- **Type** : Stream cipher
- **Taille de clé** : 80 bits
- **Caractéristiques** : 
  - Très simple, 3 registres à décalage
  - Sélectionné dans eSTREAM portfolio
  - Efficace en hardware et software

### 4. Grain (v1/128)
- **Type** : Stream cipher
- **Taille de clé** : 80 bits (Grain v1) ou 128 bits (Grain 128)
- **Caractéristiques** : 
  - Architecture LFSR + NLFSR
  - Optimisé pour hardware
  - Sélectionné dans eSTREAM portfolio

### 5. MICKEY (2.0)
- **Type** : Stream cipher
- **Taille de clé** : 80 bits
- **Caractéristiques** : 
  - Combinaisons LFSR/NLFSR avec contrôle d'horloge
  - Bon compromis compacité/robustesse

### 6. SPECK
- **Type** : Block cipher
- **Taille de bloc** : Variable (32, 48, 64, 96, 128 bits)
- **Taille de clé** : Variable
- **Caractéristiques** : 
  - Optimisé pour software
  - Famille d'algorithmes

### 7. SIMON
- **Type** : Block cipher
- **Taille de bloc** : Variable (32, 48, 64, 96, 128 bits)
- **Taille de clé** : Variable
- **Caractéristiques** : 
  - Optimisé pour hardware
  - Famille d'algorithmes (complémentaire à SPECK)

### 8. CHASKEY
- **Type** : MAC (Message Authentication Code)
- **Caractéristiques** : 
  - Ultra-léger
  - Basé sur Chaskey-Block

### 9. PHOTON
- **Type** : Hash function
- **Taille de sortie** : Variable
- **Caractéristiques** : 
  - Sponge construction
  - Optimisé pour hardware

### 10. SPONGENT
- **Type** : Hash function
- **Taille de sortie** : Variable
- **Caractéristiques** : 
  - Sponge construction
  - Ultra-compact

## Critères de sélection pour le Top 5

Les critères suivants seront utilisés pour sélectionner les 5 meilleurs algorithmes :

1. **Sécurité** : Niveau de sécurité garanti (résistance aux attaques connues)
2. **Performance** : Temps d'exécution, débit
3. **Empreinte mémoire** : RAM et ROM nécessaires
4. **Consommation énergétique** : Efficacité énergétique
5. **Flexibilité** : Support de différents modes (chiffrement, authentification, hash)
6. **Standardisation** : Support institutionnel (NIST, ISO, etc.)

## Références

- NIST Lightweight Cryptography Standardization: https://csrc.nist.gov/projects/lightweight-cryptography
- eSTREAM Portfolio: https://www.ecrypt.eu.org/stream/
- ISO/IEC 29192 (Lightweight Cryptography)

