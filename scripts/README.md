# 🛠️ Scripts - Wayne Industries Security System

## 📋 Scripts de Produção

### 🚀 Execução Principal
- **[run.sh](./run.sh)** - Script principal para executar o sistema

### 🗄️ Configuração Inicial
- **[setup_database.py](./setup_database.py)** - Configura e inicializa o banco de dados
- **[add_sample_data.py](./add_sample_data.py)** - Adiciona dados iniciais de exemplo

## 🚀 Como Usar

### Primeira Execução
```bash
# Torna o script executável
chmod +x scripts/run.sh

# Executa configuração inicial
python3 scripts/setup_database.py
python3 scripts/add_sample_data.py

# Executa o sistema
./scripts/run.sh
```

### Uso Diário
```bash
# Apenas execute o sistema
./scripts/run.sh
```

## 📝 Descrição dos Scripts

### run.sh
- Configura ambiente virtual automaticamente
- Instala dependências necessárias
- Executa o sistema principal

### setup_database.py
- Cria estrutura completa do banco de dados
- Configura tabelas e índices
- Adiciona dados básicos do sistema

### add_sample_data.py
- Popula banco com dados de exemplo
- Cria usuários de demonstração
- Adiciona recursos e categorias de exemplo

## ⚠️ Requisitos

- Python 3.8+
- Permissões de execução para scripts shell

## 📞 Suporte

Em caso de problemas com os scripts, verifique:
1. Permissões de execução: `chmod +x scripts/*.sh`
2. Python instalado: `python3 --version`
3. Dependências: `pip install -r requirements.txt`
