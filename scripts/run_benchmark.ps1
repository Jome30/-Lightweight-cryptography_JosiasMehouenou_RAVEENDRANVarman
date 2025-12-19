# Script PowerShell pour lancer le benchmark sur Windows

Write-Host "==========================================" -ForegroundColor Cyan
Write-Host "Lightweight Cryptography Benchmark" -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host ""

# Vérifier si Docker est disponible
if (Get-Command docker -ErrorAction SilentlyContinue) {
    Write-Host "🐳 Utilisation de Docker..." -ForegroundColor Green
    docker-compose up --build
} else {
    Write-Host "🐍 Exécution locale avec Python..." -ForegroundColor Yellow
    
    # Vérifier si Python est disponible
    if (Get-Command python -ErrorAction SilentlyContinue) {
        python src/benchmark/benchmark.py
    } else {
        Write-Host "❌ Python n'est pas installé ou n'est pas dans le PATH" -ForegroundColor Red
        exit 1
    }
}

Write-Host ""
Write-Host "✅ Benchmark terminé!" -ForegroundColor Green
Write-Host "📊 Résultats disponibles dans results/" -ForegroundColor Cyan

