#!/usr/bin/env python3
"""
Template pour implémenter un nouvel algorithme de cryptographie légère

Pour ajouter un nouvel algorithme:
1. Copier ce fichier et le renommer (ex: present.py, trivium.py)
2. Implémenter les fonctions encrypt/decrypt
3. Créer une fonction get_<algo>_functions() qui retourne un dict
4. Ajouter l'algorithme dans benchmark.py
"""

from typing import bytes, Dict, Callable


def algorithm_encrypt(key: bytes, plaintext: bytes, **kwargs) -> bytes:
    """
    Fonction de chiffrement pour l'algorithme
    
    Args:
        key: Clé de chiffrement
        plaintext: Données à chiffrer
        **kwargs: Paramètres additionnels (nonce, IV, etc.)
        
    Returns:
        Données chiffrées
    """
    # TODO: Implémenter le chiffrement
    raise NotImplementedError("À implémenter")


def algorithm_decrypt(key: bytes, ciphertext: bytes, **kwargs) -> bytes:
    """
    Fonction de déchiffrement pour l'algorithme
    
    Args:
        key: Clé de déchiffrement
        ciphertext: Données à déchiffrer
        **kwargs: Paramètres additionnels (nonce, IV, etc.)
        
    Returns:
        Données déchiffrées
    """
    # TODO: Implémenter le déchiffrement
    raise NotImplementedError("À implémenter")


def get_algorithm_functions() -> Dict[str, Callable]:
    """
    Retourne un dictionnaire avec les fonctions encrypt/decrypt
    configurées pour le benchmark
    
    Returns:
        {
            'encrypt': fonction_encrypt,
            'decrypt': fonction_decrypt
        }
    """
    # Générer/gérer la clé
    key = b'default_key_16bytes'  # À adapter
    
    def encrypt(data: bytes) -> bytes:
        """Wrapper pour le chiffrement"""
        return algorithm_encrypt(key, data)
    
    def decrypt(data: bytes) -> bytes:
        """Wrapper pour le déchiffrement"""
        return algorithm_decrypt(key, data)
    
    return {
        'encrypt': encrypt,
        'decrypt': decrypt
    }

