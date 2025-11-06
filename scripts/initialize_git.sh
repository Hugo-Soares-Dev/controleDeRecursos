#!/bin/bash
# Comandos Git para inicializar e fazer o primeiro commit

echo "🦇 SISTEMA DE GERENCIAMENTO DE SEGURANÇA - WAYNE INDUSTRIES"
echo "Preparando para versionamento..."
echo

# Inicializar repositório Git
git init

# Configurar usuário (ajuste conforme necessário)
echo "Configurando Git..."
git config --global user.name "Hugo"
git config --global user.email "hugo@wayneind.com"

# Adicionar todos os arquivos
echo "Adicionando arquivos..."
git add .

# Commit inicial
echo "Fazendo commit inicial..."
git commit -m "feat: Sistema de Gerenciamento de Segurança Wayne Industries

✨ FUNCIONALIDADES IMPLEMENTADAS:
- 🔐 Sistema de autenticação com 3 níveis de acesso
- 📊 Dashboard interativo com estatísticas em tempo real  
- 📋 CRUD completo para recursos de segurança
- 🛡️ Controle de permissões baseado em roles
- 💾 Banco SQLite local com hashes bcrypt
- 🎨 Interface moderna CustomTkinter responsiva

🏗️ ARQUITETURA:
- 📁 16 arquivos Python organizados em MVC
- 🗄️ 5 tabelas SQLite otimizadas
- 🔧 Separação clara de responsabilidades
- 📚 Documentação completa PT-BR

👤 USUÁRIOS DE TESTE:
- admin / admin123 (Administrador - Acesso Total)
- gerente1 / gerente123 (Gerente - Dashboard + Recursos)
- func1 / func123 (Funcionário - Apenas Visualização)

🚀 EXECUÇÃO:
./run.sh

🎯 TECNOLOGIAS:
- Python 3.8+, SQLite, CustomTkinter, bcrypt
- Ambiente virtual automático
- Cross-platform (Linux/Windows/Mac)"

echo
echo "✅ COMMIT REALIZADO COM SUCESSO!"
echo
echo "📋 PRÓXIMOS PASSOS:"
echo "1. Criar repositório no GitHub/GitLab"
echo "2. Adicionar remote: git remote add origin <URL>"  
echo "3. Push inicial: git push -u origin main"
echo
echo "🎉 PROJETO PRONTO PARA PRODUÇÃO!"
