# Sistema de Gerenciamento de Segurança - Indústrias Wayne
## Documentação Técnica Completa

### 📋 Resumo do Projeto
Sistema desktop desenvolvido em Python para controle de acesso e gerenciamento de recursos de segurança das Indústrias Wayne. Implementa autenticação baseada em roles, CRUD de recursos e dashboard de visualização, tudo funcionando localmente com SQLite.

---

## 🏗️ Arquitetura da Aplicação

### Estrutura de Arquivos
```
projetopython/
├── main.py                 # Ponto de entrada da aplicação
├── config.py               # Configurações gerais (cores, caminhos, etc.)
├── requirements.txt        # Dependências do projeto
├── run.sh                  # Script de execução automatizado
├── README.md               # Documentação do usuário
│
├── database/               # Camada de dados
│   ├── __init__.py
│   ├── connection.py       # Gerenciador de conexão SQLite
│   ├── models.py           # Modelos de dados (dataclasses)
│   └── schema.sql          # Esquema do banco de dados
│
├── gui/                    # Interface gráfica (CustomTkinter)
│   ├── __init__.py
│   ├── components.py       # Componentes reutilizáveis
│   ├── login_window.py     # Tela de login
│   ├── main_window.py      # Dashboard principal
│   └── resources_window.py # Gerenciamento de recursos
│
├── services/               # Lógica de negócio
│   ├── __init__.py
│   ├── auth_service.py     # Serviços de autenticação
│   └── resource_service.py # Serviços de recursos
│
├── utils/                  # Utilitários
│   ├── __init__.py
│   ├── permissions.py      # Sistema de permissões
│   └── security.py         # Utilitários de segurança
│
└── data/                   # Dados da aplicação
    └── seguranca_wayne.db  # Banco SQLite (criado automaticamente)
```

### Tecnologias Utilizadas
- **Python 3.8+**: Linguagem principal
- **SQLite**: Banco de dados local
- **CustomTkinter 5.2.2**: Interface gráfica moderna
- **bcrypt**: Hash de senhas
- **tkinter.ttk**: Componentes de tabela

---

## 🗄️ Esquema do Banco de Dados SQLite

### Tabelas Principais

#### 1. `niveis_acesso`
```sql
CREATE TABLE niveis_acesso (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome VARCHAR(50) UNIQUE NOT NULL,           -- funcionario, gerente, admin_seguranca
    descricao TEXT,
    nivel_hierarquia INTEGER NOT NULL,         -- 1, 2, 3 (ordem de privilégios)
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

#### 2. `usuarios`
```sql
CREATE TABLE usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username VARCHAR(50) UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,               -- Hash bcrypt
    nome_completo VARCHAR(100) NOT NULL,
    email VARCHAR(100),
    nivel_acesso_id INTEGER NOT NULL,
    ativo BOOLEAN DEFAULT TRUE,
    ultimo_login TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (nivel_acesso_id) REFERENCES niveis_acesso(id)
);
```

#### 3. `categorias_recursos`
```sql
CREATE TABLE categorias_recursos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome VARCHAR(50) UNIQUE NOT NULL,          -- equipamentos, veiculos, dispositivos_de_seguranca
    descricao TEXT,
    icone VARCHAR(50),                         -- Nome do ícone para UI
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

#### 4. `recursos`
```sql
CREATE TABLE recursos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome VARCHAR(100) NOT NULL,
    descricao TEXT,
    categoria_id INTEGER NOT NULL,
    codigo_identificacao VARCHAR(50) UNIQUE,
    localizacao VARCHAR(100),
    status VARCHAR(20) DEFAULT 'ativo',        -- ativo, manutencao, inativo
    data_aquisicao DATE,
    valor_aquisicao DECIMAL(10,2),
    observacoes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_by INTEGER,
    FOREIGN KEY (categoria_id) REFERENCES categorias_recursos(id),
    FOREIGN KEY (created_by) REFERENCES usuarios(id)
);
```

#### 5. `log_atividades` (Auditoria)
```sql
CREATE TABLE log_atividades (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    usuario_id INTEGER NOT NULL,
    acao VARCHAR(50) NOT NULL,                 -- login, logout, criar_recurso, etc.
    tabela_afetada VARCHAR(50),
    registro_id INTEGER,
    detalhes TEXT,
    ip_address VARCHAR(45),
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
);
```

### Dados Pré-carregados
- **3 Níveis de Acesso**: funcionario, gerente, admin_seguranca
- **3 Categorias**: equipamentos, veiculos, dispositivos_de_seguranca
- **3 Usuários Teste**: admin, gerente1, func1
- **4 Recursos Exemplo**: Sistema de câmeras, Batmóvel, Scanner biométrico, Computador central

---

## 🔐 Sistema de Controle de Acesso

### Níveis de Permissão

#### 1. **Funcionário** (`funcionario`)
- ✅ Visualizar dashboard
- ❌ Gerenciar recursos
- ❌ Gerenciar usuários
- ❌ Configurações administrativas

#### 2. **Gerente** (`gerente`)
- ✅ Visualizar dashboard
- ✅ **Visualizar recursos**
- ✅ **Criar/Editar/Excluir recursos**
- ❌ Gerenciar usuários
- ❌ Configurações administrativas

#### 3. **Administrador de Segurança** (`admin_seguranca`)
- ✅ **Acesso completo a todas as funcionalidades**
- ✅ Gerenciar usuários
- ✅ Configurações do sistema
- ✅ Visualizar logs de auditoria

### Implementação de Autorização

#### Arquivo: `utils/permissions.py`
```python
class Permission(Enum):
    VIEW_DASHBOARD = "view_dashboard"
    VIEW_RESOURCES = "view_resources"
    CREATE_RESOURCE = "create_resource"
    EDIT_RESOURCE = "edit_resource"
    DELETE_RESOURCE = "delete_resource"
    # ... outras permissões

class PermissionManager:
    ROLE_PERMISSIONS = {
        Role.FUNCIONARIO: [Permission.VIEW_DASHBOARD],
        Role.GERENTE: [Permission.VIEW_DASHBOARD, Permission.VIEW_RESOURCES, ...],
        Role.ADMIN_SEGURANCA: [# Todas as permissões]
    }
```

#### Exemplo de Controle na Interface:
```python
# Em main_window.py - Esconde botão para funcionários
if not permissions.can_access_resource_management(self.user.nivel_acesso.nome):
    self.manage_resources_button.configure(state='disabled')
    self.manage_resources_button.pack_forget()  # Remove da interface
```

---

## 🖼️ Telas e Componentes da Interface

### Principais Janelas da Aplicação

#### 1. **TelaLogin** (`gui/login_window.py`)
- **Função**: Autenticação de usuários
- **Componentes**: Campo usuário, senha, botão login
- **Validação**: Verificação de credenciais no SQLite
- **Redirecionamento**: Para dashboard baseado no nível de acesso

#### 2. **TelaDashboard** (`gui/main_window.py`)
- **Função**: Painel principal com estatísticas
- **Componentes**: 
  - Cards com contadores (total recursos, por status, por categoria)
  - Tabela de recursos recentes
  - Menu lateral com botões condicionais
- **Autorização**: Botões visíveis conforme nível do usuário

#### 3. **TelaGerenciarRecursos** (`gui/resources_window.py`)
- **Função**: CRUD completo de recursos
- **Componentes**:
  - **Lista**: Treeview com busca e filtros
  - **Formulário**: Campos para nome, descrição, categoria, código, localização, status
  - **Botões**: Novo, Salvar, Editar, Excluir (estados dinâmicos)
- **Validação**: Campos obrigatórios, códigos únicos

### Componentes Reutilizáveis (`gui/components.py`)
```python
class WayneButton(ctk.CTkButton):        # Botão estilizado
class WayneEntry(ctk.CTkEntry):          # Campo de entrada
class WayneLabel(ctk.CTkLabel):          # Rótulo
class WayneFrame(ctk.CTkFrame):          # Container
class ConfirmDialog(ctk.CTkToplevel):    # Dialog de confirmação
```

---

## 🔄 Fluxo de Autenticação e Autorização

### 1. **Processo de Login**
```
Usuário insere credenciais
    ↓
AuthService.authenticate(username, password)
    ↓
Busca usuário no banco + verifica hash bcrypt
    ↓
Retorna objeto Usuario com NivelAcesso
    ↓
MainWindow carregada com permissões específicas
```

### 2. **Controle de Permissões na Interface**
```python
# Exemplo: Esconder funcionalidades por nível
def setup_navigation_menu(self):
    # Dashboard sempre visível
    self.create_dashboard_button()
    
    # Recursos apenas para gerente+ 
    if permissions.can_access_resource_management(self.user.nivel_acesso.nome):
        self.create_resources_button()
    
    # Admin apenas para admin_seguranca
    if permissions.can_view_admin_features(self.user.nivel_acesso.nome):
        self.create_admin_button()
```

### 3. **Estados de Formulário**
```python
# Em resources_window.py
def set_form_state(self, state):
    if state == 'new':     # Formulário vazio
        # Apenas botão "Novo" ativo
    elif state == 'view':  # Visualizando recurso
        # Botões "Editar" e "Excluir" ativos, campos desabilitados
    elif state == 'edit':  # Editando
        # Apenas botão "Salvar" ativo, campos habilitados
```

---

## 🚀 Execução da Aplicação

### Método 1: Script Automatizado
```bash
./run.sh
```

### Método 2: Manual
```bash
# Criar ambiente virtual
python3 -m venv venv

# Ativar ambiente
source venv/bin/activate

# Instalar dependências
pip install customtkinter bcrypt

# Executar
python main.py
```

### Usuários de Teste
| Usuário | Senha | Nível | Funcionalidades |
|---------|-------|-------|----------------|
| `admin` | `admin123` | Admin Segurança | Acesso completo |
| `gerente1` | `gerente123` | Gerente | Dashboard + Recursos |
| `func1` | `func123` | Funcionário | Apenas Dashboard |

---

## 💡 Funcionalidades Implementadas

### ✅ **Controle de Acesso**
- Login com hash bcrypt
- 3 níveis hierárquicos de permissão
- Interface adaptativa baseada em roles
- Sessão de usuário persistente

### ✅ **Gestão de Recursos**
- CRUD completo (Create, Read, Update, Delete)
- Categorização (equipamentos, veículos, dispositivos)
- Busca e filtros
- Validação de dados
- Estados de formulário inteligentes

### ✅ **Dashboard de Visualização**
- Estatísticas em tempo real
- Contadores por status e categoria
- Lista de recursos recentes
- Interface responsiva

### ✅ **Segurança e Auditoria**
- Senhas hasheadas com bcrypt
- Estrutura para logs de atividades
- Validação de entrada de dados
- Controle de sessão

---

## 🏆 Arquitetura Técnica Destacada

### **Padrão MVC Adaptado**
- **Model**: `database/models.py` + `services/`
- **View**: `gui/` (CustomTkinter)
- **Controller**: `services/` + lógica nas views

### **Separação de Responsabilidades**
- **Database Layer**: Conexão e queries SQLite
- **Service Layer**: Lógica de negócio
- **UI Layer**: Interface e interação
- **Utils Layer**: Funcionalidades transversais

### **Princípios SOLID Aplicados**
- **Single Responsibility**: Cada classe tem função específica
- **Open/Closed**: Extensível via herança (componentes GUI)
- **Dependency Inversion**: Services injetados nas views

Este sistema representa uma solução completa e profissional para gerenciamento de segurança, implementando as melhores práticas de desenvolvimento desktop com Python.
