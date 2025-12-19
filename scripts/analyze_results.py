#!/usr/bin/env python3
"""
Script pour analyser et visualiser les résultats du benchmark
"""

import json
import sys
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Configuration du style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 8)


def load_results(results_dir: str = "results") -> pd.DataFrame:
    """Charge les résultats depuis les fichiers JSON"""
    results_path = Path(results_dir)
    
    # Trouver le fichier JSON le plus récent
    json_files = list(results_path.glob("benchmark_results_*.json"))
    if not json_files:
        print("❌ Aucun fichier de résultats trouvé")
        sys.exit(1)
    
    latest_file = max(json_files, key=lambda p: p.stat().st_mtime)
    print(f"📊 Chargement des résultats: {latest_file}")
    
    with open(latest_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    return pd.DataFrame(data)


def create_visualizations(df: pd.DataFrame, output_dir: str = "results"):
    """Crée des visualisations des résultats"""
    output_path = Path(output_dir)
    
    # 1. Comparaison des temps de chiffrement
    plt.figure(figsize=(12, 6))
    df_sorted = df.sort_values('encrypt_time_mean')
    plt.barh(df_sorted['algorithm'], df_sorted['encrypt_time_mean'])
    plt.xlabel('Temps moyen (ms)')
    plt.title('Comparaison des temps de chiffrement')
    plt.tight_layout()
    plt.savefig(output_path / 'encryption_time_comparison.png', dpi=300)
    print("✅ Graphique créé: encryption_time_comparison.png")
    
    # 2. Comparaison des débits
    plt.figure(figsize=(12, 6))
    df_sorted = df.sort_values('throughput_encrypt', ascending=False)
    plt.barh(df_sorted['algorithm'], df_sorted['throughput_encrypt'])
    plt.xlabel('Débit (Mbps)')
    plt.title('Comparaison des débits de chiffrement')
    plt.tight_layout()
    plt.savefig(output_path / 'throughput_comparison.png', dpi=300)
    print("✅ Graphique créé: throughput_comparison.png")
    
    # 3. Comparaison mémoire vs performance
    plt.figure(figsize=(10, 8))
    plt.scatter(df['memory_usage'], df['encrypt_time_mean'], s=100, alpha=0.6)
    for idx, row in df.iterrows():
        plt.annotate(row['algorithm'], 
                    (row['memory_usage'], row['encrypt_time_mean']),
                    fontsize=8)
    plt.xlabel('Consommation mémoire (MB)')
    plt.ylabel('Temps de chiffrement (ms)')
    plt.title('Mémoire vs Performance')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(output_path / 'memory_vs_performance.png', dpi=300)
    print("✅ Graphique créé: memory_vs_performance.png")
    
    # 4. Overhead
    plt.figure(figsize=(12, 6))
    df_sorted = df.sort_values('overhead_percent')
    plt.barh(df_sorted['algorithm'], df_sorted['overhead_percent'])
    plt.xlabel('Overhead (%)')
    plt.title('Comparaison de l\'overhead (taille chiffrée vs originale)')
    plt.tight_layout()
    plt.savefig(output_path / 'overhead_comparison.png', dpi=300)
    print("✅ Graphique créé: overhead_comparison.png")


def print_analysis(df: pd.DataFrame):
    """Affiche une analyse textuelle des résultats"""
    print("\n" + "="*60)
    print("ANALYSE DES RÉSULTATS")
    print("="*60)
    
    # Top 5 par vitesse
    print("\n🏆 Top 5 - Vitesse de chiffrement:")
    top5_speed = df.nsmallest(5, 'encrypt_time_mean')
    for idx, row in top5_speed.iterrows():
        print(f"  {row['algorithm']:20s}: {row['encrypt_time_mean']:8.4f} ms")
    
    # Top 5 par débit
    print("\n🚀 Top 5 - Débit:")
    top5_throughput = df.nlargest(5, 'throughput_encrypt')
    for idx, row in top5_throughput.iterrows():
        print(f"  {row['algorithm']:20s}: {row['throughput_encrypt']:8.2f} Mbps")
    
    # Top 5 par efficacité mémoire
    print("\n💾 Top 5 - Efficacité mémoire:")
    top5_memory = df.nsmallest(5, 'memory_usage')
    for idx, row in top5_memory.iterrows():
        print(f"  {row['algorithm']:20s}: {row['memory_usage']:8.2f} MB")
    
    # Statistiques générales
    print("\n📊 Statistiques générales:")
    print(f"  Temps moyen (chiffrement): {df['encrypt_time_mean'].mean():.4f} ms")
    print(f"  Débit moyen: {df['throughput_encrypt'].mean():.2f} Mbps")
    print(f"  Mémoire moyenne: {df['memory_usage'].mean():.2f} MB")
    print(f"  Overhead moyen: {df['overhead_percent'].mean():.2f} %")


def main():
    """Fonction principale"""
    print("🔍 Analyse des résultats du benchmark\n")
    
    # Charger les résultats
    df = load_results()
    
    # Afficher l'analyse
    print_analysis(df)
    
    # Créer les visualisations
    print("\n📈 Création des visualisations...")
    create_visualizations(df)
    
    print("\n✅ Analyse terminée!")


if __name__ == "__main__":
    main()

