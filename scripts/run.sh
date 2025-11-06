#!/bin/bash
# Script para executar o Sistema de Gerenciamento de Segurança - Wayne Industries

# Cores para output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${YELLOW}=== Sistema de Gerenciamento de Segurança - Indústrias Wayne ===${NC}"
echo

# Vai para o diretório raiz do projeto (um nível acima)
cd "$(dirname "$0")/.." || exit 1

# Verifica se o Python está instalado
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}Erro: Python3 não está instalado${NC}"
    exit 1
fi

# Verifica se o ambiente virtual existe
if [ ! -d "venv" ]; then
    echo -e "${YELLOW}Criando ambiente virtual...${NC}"
    python3 -m venv venv
fi

# Ativa o ambiente virtual
echo -e "${YELLOW}Ativando ambiente virtual...${NC}"
source venv/bin/activate

# Instala dependências se necessário
if [ ! -f "venv/installed" ]; then
    echo -e "${YELLOW}Instalando dependências...${NC}"
    pip install --upgrade pip
    pip install customtkinter==5.2.0
    pip install bcrypt==4.0.1
    touch venv/installed
    echo -e "${GREEN}Dependências instaladas com sucesso!${NC}"
fi

# Cria diretório de dados se não existir
if [ ! -d "data" ]; then
    mkdir -p data
fi

# Cria diretório de logs se não existir
if [ ! -d "logs" ]; then
    mkdir -p logs
fi

echo -e "${GREEN}Iniciando aplicação...${NC}"
echo -e "${YELLOW}Usuários de teste:${NC}"
echo -e "  ${GREEN}admin / admin123${NC} (Administrador)"
echo -e "  ${GREEN}gerente1 / gerente123${NC} (Gerente)"
echo -e "  ${GREEN}func1 / func123${NC} (Funcionário)"
echo

python main.py
