#!/bin/bash
# Script para preparar o projeto para produção/commit

echo "🧹 Limpando estrutura do projeto..."

# Remove cache Python
find . -name "__pycache__" -type d -exec rm -rf {} + 2>/dev/null || true
find . -name "*.pyc" -delete 2>/dev/null || true

# Remove banco de dados (será recriado)
rm -f data/seguranca_wayne.db

# Remove logs antigos
rm -f logs/*.log 2>/dev/null || true

# Remove ambiente virtual se existir
if [ -d "venv" ]; then
    echo "Removendo ambiente virtual..."
    rm -rf venv
fi

echo "✅ Projeto limpo e pronto para commit!"
echo ""
echo "📁 Estrutura final:"
echo "├── .gitignore"
echo "├── README.md"
echo "├── DOCUMENTACAO_TECNICA.md" 
echo "├── GUIA_USO.md"
echo "├── requirements.txt"
echo "├── run.sh"
echo "├── main.py"
echo "├── config.py"
echo "├── database/"
echo "├── gui/"
echo "├── services/"
echo "├── utils/"
echo "├── data/ (banco será criado automaticamente)"
echo "└── logs/ (logs serão criados automaticamente)"
echo ""
echo "🚀 Para executar após clone:"
echo "   ./run.sh"
