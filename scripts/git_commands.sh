#!/bin/bash
# Comandos Git para versionamento do projeto

echo "🔧 PREPARANDO REPOSITÓRIO GIT..."

# Inicializar repositório (se não existir)
if [ ! -d ".git" ]; then
    echo "Inicializando repositório Git..."
    git init
else
    echo "Repositório Git já existe"
fi

echo ""
echo "📁 ESTRUTURA DO PROJETO:"
echo "✅ Código fonte: 15+ arquivos Python organizados"
echo "✅ Documentação: README.md + docs técnicas"  
echo "✅ Configuração: .gitignore + requirements.txt"
echo "✅ Scripts: run.sh (execução) + clean.sh (limpeza)"
echo ""

echo "📋 COMANDOS PARA COMMIT:"
echo ""
echo "# 1. Adicionar todos os arquivos"
echo "git add ."
echo ""
echo "# 2. Fazer commit inicial"  
echo 'git commit -m "feat: Sistema de Gerenciamento de Segurança Wayne Industries

- ✅ Sistema desktop Python com CustomTkinter
- ✅ Autenticação com 3 níveis (funcionario/gerente/admin)
- ✅ CRUD completo de recursos de segurança
- ✅ Dashboard com estatísticas em tempo real
- ✅ Banco SQLite local com hashes bcrypt
- ✅ Interface adaptativa baseada em permissões
- ✅ Arquitetura MVC bem estruturada
- ✅ Documentação completa PT-BR

Usuários teste:
- admin/admin123 (Administrador)
- gerente1/gerente123 (Gerente) 
- func1/func123 (Funcionário)

Execução: ./run.sh"'
echo ""
echo "# 3. Adicionar remote (substitua pela URL do seu repo)"
echo "git remote add origin <URL_DO_REPOSITORIO>"
echo ""
echo "# 4. Push inicial"
echo "git push -u origin main"
echo ""

echo "🎯 VALIDAÇÃO PRÉ-COMMIT:"

# Verificar se arquivos essenciais existem
files_to_check=(
    "main.py"
    "README.md" 
    "requirements.txt"
    "run.sh"
    "database/connection.py"
    "gui/login_window.py"
    "services/auth_service.py"
    ".gitignore"
)

for file in "${files_to_check[@]}"; do
    if [ -f "$file" ]; then
        echo "✅ $file"
    else
        echo "❌ $file - FALTANDO!"
    fi
done

echo ""
echo "📊 ESTATÍSTICAS:"
echo "Arquivos Python: $(find . -name "*.py" -not -path "./.git/*" | wc -l)"
echo "Arquivos Markdown: $(find . -name "*.md" -not -path "./.git/*" | wc -l)"  
echo "Total arquivos: $(find . -type f -not -path "./.git/*" | wc -l)"

echo ""
echo "🚀 PRONTO PARA COMMIT!"
echo "Execute os comandos git acima para versionar o projeto."
