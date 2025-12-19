#!/bin/bash
# Script pour lancer le benchmark

echo "=========================================="
echo "Lightweight Cryptography Benchmark"
echo "=========================================="
echo ""

# Vérifier si Docker est disponible
if command -v docker &> /dev/null; then
    echo "🐳 Utilisation de Docker..."
    docker-compose up --build
else
    echo "🐍 Exécution locale avec Python..."
    python src/benchmark/benchmark.py
fi

echo ""
echo "✅ Benchmark terminé!"
echo "📊 Résultats disponibles dans results/"

