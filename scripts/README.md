# 🛠️ Scripts - Wayne Industries Security System

## 📋 Scripts Disponíveis

### 🚀 Execução e Setup
- **[run.sh](./run.sh)** - Script principal para executar o sistema
- **[setup_database.py](./setup_database.py)** - Inicializa o banco de dados
- **[initialize_git.sh](./initialize_git.sh)** - Configura repositório Git

### 🗄️ Gerenciamento de Dados
- **[add_sample_data.py](./add_sample_data.py)** - Adiciona dados de exemplo
- **[recreate_db.py](./recreate_db.py)** - Recria o banco de dados do zero
- **[fix_passwords.py](./fix_passwords.py)** - Corrige senhas de usuários

### 🧹 Manutenção
- **[clean.sh](./clean.sh)** - Limpa arquivos temporários e cache
- **[git_commands.sh](./git_commands.sh)** - Comandos Git úteis

## 🚀 Como Usar

### Primeira Execução (Setup Completo)
```bash
# Torna os scripts executáveis
chmod +x scripts/*.sh

# Executa setup completo
./scripts/setup_database.py
./scripts/add_sample_data.py
./scripts/run.sh
```

### Execução Diária
```bash
# Apenas execute o sistema
./scripts/run.sh
```

### Reset Completo do Sistema
```bash
# Limpa tudo e recomeça
./scripts/clean.sh
./scripts/recreate_db.py
./scripts/add_sample_data.py
```

## 📝 Descrição Detalhada

### run.sh
- Cria ambiente virtual se não existir
- Instala dependências automaticamente
- Configura banco se necessário
- Executa o sistema principal

### setup_database.py
- Cria estrutura de tabelas
- Adiciona dados iniciais mínimos
- Verifica integridade do banco

### add_sample_data.py
- Popula banco com dados de exemplo
- Cria usuários de teste
- Adiciona recursos e categorias de exemplo

### clean.sh
- Remove arquivos `__pycache__`
- Limpa logs antigos
- Remove arquivos temporários

### recreate_db.py
- **⚠️ CUIDADO**: Apaga todo o banco existente
- Recria estrutura do zero
- Use apenas se necessário

## ⚠️ Avisos Importantes

### Scripts Destrutivos
- `recreate_db.py` - Apaga todos os dados
- `clean.sh` - Remove arquivos de cache

### Permissões
```bash
# Torna scripts executáveis
chmod +x scripts/*.sh
```

### Dependências
Certifique-se de que o Python 3.8+ está instalado:
```bash
python3 --version
```

## 🔧 Customização

Para modificar os scripts:
1. Faça backup dos originais
2. Teste em ambiente de desenvolvimento
3. Documente as mudanças
4. Atualize este README

## 📞 Troubleshooting

### Erro de Permissão
```bash
chmod +x scripts/*.sh
```

### Erro de Dependências
```bash
pip install -r requirements.txt
```

### Banco Corrompido
```bash
./scripts/recreate_db.py
./scripts/add_sample_data.py
```
