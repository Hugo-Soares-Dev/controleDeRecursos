# 🦇 Sistema de Gerenciamento de Segurança - Indústrias Wayne

## 📋 Descrição
Sistema desktop desenvolvido em Python para controle de acesso e gerenciamento de recursos de segurança das Indústrias Wayne. Implementa autenticação baseada em roles, CRUD de recursos e dashboard de visualização, tudo funcionando localmente com SQLite.

## 📁 Estrutura do Projeto
```
├── main.py              # Arquivo principal
├── config.py            # Configurações do sistema
├── requirements.txt     # Dependências Python
├── gui/                 # Interface gráfica (CustomTkinter)
├── services/            # Lógica de negócio
├── database/            # Modelos e esquema do banco
├── utils/              # Utilitários (permissões, segurança)
├── data/               # Banco de dados SQLite
├── logs/               # Arquivos de log
├── docs/               # Documentação do projeto
├── tests/              # Arquivos de teste
└── scripts/            # Scripts de configuração e utilitários
```

## 🚀 Execução Rápida
```bash
# Execução automatizada (recomendado)
./scripts/run.sh

# Ou manual
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py
```

## 🔐 Credenciais de Teste
| Usuário | Senha | Nível | Acesso |
|---------|-------|-------|--------|
| `admin` | `admin123` | Administrador | Completo |
| `gerente1` | `gerente123` | Gerente | Dashboard + Recursos |
| `func1` | `func123` | Funcionário | Apenas Dashboard |

## 🏗️ Tecnologias
- **Python 3.8+**: Linguagem principal
- **SQLite**: Banco de dados local (arquivo .db)
- **CustomTkinter**: Interface gráfica moderna
- **bcrypt**: Hash seguro de senhas

## 📁 Estrutura do Projeto
```
projetopython/
├── main.py                 # 🚀 Ponto de entrada
├── config.py               # ⚙️ Configurações gerais
├── run.sh                  # 🎯 Script de execução
├── requirements.txt        # 📦 Dependências
├── database/
│   ├── connection.py       # 🔌 Conexão SQLite
│   ├── models.py          # 📊 Modelos de dados
│   └── schema.sql         # 🗄️ Schema do banco
├── gui/
│   ├── login_window.py     # 🔐 Tela de login
│   ├── main_window.py      # 📈 Dashboard principal
│   ├── resources_window.py # 📋 Gestão de recursos
│   └── components.py       # 🧩 Componentes reutilizáveis
├── services/
│   ├── auth_service.py     # 👤 Autenticação
│   └── resource_service.py # 📦 Gestão de recursos
└── utils/
    ├── permissions.py      # 🔒 Controle de permissões
    └── security.py         # 🛡️ Segurança e hashing
```

## 🎯 Funcionalidades por Nível

### 👤 Funcionário (`func1/func123`)
- ✅ Visualizar dashboard com estatísticas
- ❌ Gerenciar recursos

### 👩‍💼 Gerente (`gerente1/gerente123`)  
- ✅ Dashboard completo
- ✅ **Criar/Editar/Excluir recursos**
- ✅ Buscar e filtrar recursos
- ❌ Funções administrativas

### 👨‍💼 Administrador (`admin/admin123`)
- ✅ **Acesso completo a tudo**
- ✅ Gestão de usuários (preparado)
- ✅ Configurações do sistema

## 🎮 Como Usar

1. **Execute**: `./run.sh`
2. **Faça login** com qualquer credencial acima
3. **Explore**:
   - **Dashboard**: Veja estatísticas dos recursos
   - **Gerenciar Recursos** (gerente+): Adicione equipamentos, veículos, dispositivos
   - **Interface adaptativa**: Funcionalidades aparecem conforme seu nível

## 📊 Recursos Pré-cadastrados
- 🎥 Sistema de Câmeras Principal (SEC-001)
- 🚗 Batmóvel Protótipo (VEH-001) 
- 👁️ Scanner Biométrico (BIO-001)
- 💻 Computador Central (EQ-001)

## 🔧 Desenvolvimento

### Estrutura de Dados
- **SQLite local** com 5 tabelas otimizadas
- **Hashes bcrypt** para senhas
- **Sistema de roles** hierárquico
- **Logs de auditoria** preparados

### Arquitetura
- **MVC adaptado** com separação clara
- **Services** para lógica de negócio  
- **Utils** para funcionalidades transversais
- **Components** reutilizáveis na UI

## 📚 Documentação Adicional
- `DOCUMENTACAO_TECNICA.md`: Detalhes técnicos completos
- `GUIA_USO.md`: Manual do usuário detalhado

## 🐛 Resolução de Problemas

### Erro de login:
```bash
# Recriar banco
rm data/seguranca_wayne.db
./run.sh
```

### Dependências:
```bash
# Reinstalar
rm -rf venv
./run.sh
```

---

**Desenvolvido para as Indústrias Wayne** 🦇  
*"Because Gotham's security deserves the best technology"*
