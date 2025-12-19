#!/usr/bin/env python3
"""
Script principal de benchmark pour la cryptographie légère
"""

import time
import json
import sys
import os
from pathlib import Path
from typing import Dict, List, Any
import psutil
import numpy as np
import pandas as pd

# Ajouter le répertoire parent au path
sys.path.append(str(Path(__file__).parent.parent))

from benchmark.metrics import BenchmarkMetrics
from test_scenario.ultrasonic_sensor import UltrasonicSensorScenario


class LightweightCryptoBenchmark:
    """Classe principale pour le benchmark de cryptographie légère"""
    
    def __init__(self, output_dir: str = "results"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        self.metrics = BenchmarkMetrics()
        self.scenario = UltrasonicSensorScenario()
        self.results = []
        
    def benchmark_algorithm(self, algorithm_name: str, encrypt_func, decrypt_func, 
                           data: bytes) -> Dict[str, Any]:
        """
        Benchmark un algorithme spécifique
        
        Args:
            algorithm_name: Nom de l'algorithme
            encrypt_func: Fonction de chiffrement
            decrypt_func: Fonction de déchiffrement
            data: Données à chiffrer
            
        Returns:
            Dictionnaire avec les métriques de performance
        """
        print(f"\n{'='*60}")
        print(f"Benchmark: {algorithm_name}")
        print(f"{'='*60}")
        
        metrics = {
            'algorithm': algorithm_name,
            'data_size': len(data),
            'timestamp': time.time()
        }
        
        # Mesure de la mémoire avant
        process = psutil.Process(os.getpid())
        mem_before = process.memory_info().rss / 1024 / 1024  # MB
        
        # Benchmark chiffrement
        encrypt_times = []
        for _ in range(100):
            start = time.perf_counter()
            try:
                encrypted = encrypt_func(data)
                encrypt_times.append(time.perf_counter() - start)
            except Exception as e:
                print(f"Erreur lors du chiffrement: {e}")
                return None
        
        # Benchmark déchiffrement
        decrypt_times = []
        encrypted = encrypt_func(data)
        for _ in range(100):
            start = time.perf_counter()
            try:
                decrypted = decrypt_func(encrypted)
                decrypt_times.append(time.perf_counter() - start)
            except Exception as e:
                print(f"Erreur lors du déchiffrement: {e}")
                return None
        
        # Mesure de la mémoire après
        mem_after = process.memory_info().rss / 1024 / 1024  # MB
        
        # Calcul des statistiques
        metrics.update({
            'encrypt_time_mean': np.mean(encrypt_times) * 1000,  # ms
            'encrypt_time_std': np.std(encrypt_times) * 1000,
            'encrypt_time_min': np.min(encrypt_times) * 1000,
            'encrypt_time_max': np.max(encrypt_times) * 1000,
            'decrypt_time_mean': np.mean(decrypt_times) * 1000,
            'decrypt_time_std': np.std(decrypt_times) * 1000,
            'decrypt_time_min': np.min(decrypt_times) * 1000,
            'decrypt_time_max': np.max(decrypt_times) * 1000,
            'throughput_encrypt': (len(data) * 8) / np.mean(encrypt_times) / 1e6,  # Mbps
            'throughput_decrypt': (len(data) * 8) / np.mean(decrypt_times) / 1e6,
            'memory_usage': mem_after - mem_before,
            'ciphertext_size': len(encrypted),
            'overhead': len(encrypted) - len(data),
            'overhead_percent': ((len(encrypted) - len(data)) / len(data)) * 100
        })
        
        # Vérification de l'intégrité
        if decrypted == data:
            metrics['integrity_check'] = True
        else:
            metrics['integrity_check'] = False
            print(f"⚠️  ATTENTION: Échec de vérification d'intégrité pour {algorithm_name}")
        
        print(f"Temps chiffrement moyen: {metrics['encrypt_time_mean']:.4f} ms")
        print(f"Temps déchiffrement moyen: {metrics['decrypt_time_mean']:.4f} ms")
        print(f"Débit chiffrement: {metrics['throughput_encrypt']:.2f} Mbps")
        print(f"Débit déchiffrement: {metrics['throughput_decrypt']:.2f} Mbps")
        print(f"Consommation mémoire: {metrics['memory_usage']:.2f} MB")
        print(f"Overhead: {metrics['overhead_percent']:.2f}%")
        
        return metrics
    
    def run_benchmark(self, algorithms: Dict[str, Any], test_data: bytes):
        """
        Exécute le benchmark pour tous les algorithmes
        
        Args:
            algorithms: Dictionnaire {nom: {encrypt: func, decrypt: func}}
            test_data: Données de test
        """
        print(f"\n{'#'*60}")
        print(f"# BENCHMARK CRYPTOGRAPHIE LÉGÈRE")
        print(f"# Taille des données: {len(test_data)} bytes")
        print(f"# Nombre d'algorithmes: {len(algorithms)}")
        print(f"{'#'*60}\n")
        
        for name, funcs in algorithms.items():
            result = self.benchmark_algorithm(
                name,
                funcs['encrypt'],
                funcs['decrypt'],
                test_data
            )
            if result:
                self.results.append(result)
        
        # Sauvegarder les résultats
        self.save_results()
        
    def save_results(self):
        """Sauvegarde les résultats dans des fichiers JSON et CSV"""
        timestamp = time.strftime("%Y%m%d_%H%M%S")
        
        # JSON
        json_path = self.output_dir / f"benchmark_results_{timestamp}.json"
        with open(json_path, 'w', encoding='utf-8') as f:
            json.dump(self.results, f, indent=2, ensure_ascii=False)
        print(f"\n✅ Résultats sauvegardés: {json_path}")
        
        # CSV
        if self.results:
            df = pd.DataFrame(self.results)
            csv_path = self.output_dir / f"benchmark_results_{timestamp}.csv"
            df.to_csv(csv_path, index=False)
            print(f"✅ Résultats CSV sauvegardés: {csv_path}")
            
            # Statistiques résumées
            self.print_summary(df)
    
    def print_summary(self, df: pd.DataFrame):
        """Affiche un résumé des résultats"""
        print(f"\n{'='*60}")
        print("RÉSUMÉ DES RÉSULTATS")
        print(f"{'='*60}\n")
        
        # Trier par temps de chiffrement
        df_sorted = df.sort_values('encrypt_time_mean')
        
        print("Classement par vitesse de chiffrement:")
        for idx, row in df_sorted.iterrows():
            print(f"  {row['algorithm']:20s}: {row['encrypt_time_mean']:8.4f} ms "
                  f"(débit: {row['throughput_encrypt']:6.2f} Mbps)")
        
        print("\n" + "="*60)
        print("Top 5 recommandés (basé sur temps de chiffrement):")
        for idx, row in df_sorted.head(5).iterrows():
            print(f"  {row['algorithm']}")


def main():
    """Fonction principale"""
    # Créer le benchmark
    benchmark = LightweightCryptoBenchmark()
    
    # Générer des données de test (simulation d'une trame de capteur ultrason)
    test_data = benchmark.scenario.generate_sensor_frame()
    
    # TODO: Implémenter les algorithmes réels
    # Pour l'instant, on crée une structure vide
    algorithms = {
        # Les implémentations seront ajoutées dans les prochaines étapes
    }
    
    if not algorithms:
        print("⚠️  Aucun algorithme configuré. Veuillez implémenter les algorithmes.")
        print("Voir src/algorithms/ pour les implémentations.")
        return
    
    # Exécuter le benchmark
    benchmark.run_benchmark(algorithms, test_data)


if __name__ == "__main__":
    main()

