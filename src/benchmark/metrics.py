#!/usr/bin/env python3
"""
Module pour la collecte et l'analyse des métriques de benchmark
"""

import time
import psutil
import os
from typing import Dict, Any


class BenchmarkMetrics:
    """Classe pour collecter et analyser les métriques de performance"""
    
    def __init__(self):
        self.process = psutil.Process(os.getpid())
    
    def get_memory_usage(self) -> float:
        """Retourne l'utilisation mémoire en MB"""
        return self.process.memory_info().rss / 1024 / 1024
    
    def get_cpu_usage(self) -> float:
        """Retourne l'utilisation CPU en pourcentage"""
        return self.process.cpu_percent(interval=0.1)
    
    def measure_execution_time(self, func, *args, **kwargs) -> tuple:
        """
        Mesure le temps d'exécution d'une fonction
        
        Returns:
            (result, execution_time)
        """
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        return result, (end - start)
    
    def calculate_throughput(self, data_size: int, execution_time: float) -> float:
        """
        Calcule le débit en Mbps
        
        Args:
            data_size: Taille des données en bytes
            execution_time: Temps d'exécution en secondes
            
        Returns:
            Débit en Mbps
        """
        if execution_time == 0:
            return 0.0
        return (data_size * 8) / execution_time / 1e6
    
    def calculate_overhead(self, plaintext_size: int, ciphertext_size: int) -> Dict[str, Any]:
        """
        Calcule l'overhead du chiffrement
        
        Returns:
            Dictionnaire avec overhead absolu et relatif
        """
        absolute = ciphertext_size - plaintext_size
        relative = (absolute / plaintext_size * 100) if plaintext_size > 0 else 0
        return {
            'absolute': absolute,
            'relative': relative,
            'ratio': ciphertext_size / plaintext_size if plaintext_size > 0 else 0
        }

