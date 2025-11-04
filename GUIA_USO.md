# Guia de Utilização - Sistema Wayne Industries

## 🎯 Como Usar o Sistema

### 1. **Primeira Execução**
```bash
cd /home/hugo/Documentos/infinity/projetopython
./run.sh
```

O sistema irá:
- Criar ambiente virtual automaticamente
- Instalar dependências (customtkinter, bcrypt)
- Inicializar banco SQLite com senhas corretas geradas automaticamente
- Abrir a tela de login

**✅ IMPORTANTE: As senhas foram corrigidas e agora funcionam corretamente!**

### 2. **Fazendo Login**
Use uma das contas pré-configuradas:

**👨‍💼 Administrador (Acesso Total)**
- **Usuário**: `admin`
- **Senha**: `admin123`
- **Pode**: Ver dashboard, gerenciar recursos, gerenciar usuários

**👩‍💼 Gerente (Gestão de Recursos)**  
- **Usuário**: `gerente1`
- **Senha**: `gerente123`
- **Pode**: Ver dashboard, gerenciar recursos

**👤 Funcionário (Visualização)**
- **Usuário**: `func1`
- **Senha**: `func123`
- **Pode**: Apenas visualizar dashboard

### 3. **Navegando pelo Dashboard**
Após login, você verá:
- **Cards superiores**: Estatísticas gerais (total de recursos, por status, etc.)
- **Menu lateral**: Botões disponíveis conforme seu nível
- **Área central**: Tabelas e informações principais

### 4. **Gerenciando Recursos** (Gerente/Admin)
1. Clique em "Gerenciar Recursos"
2. **Lista à esquerda**: Todos os recursos cadastrados
3. **Formulário à direita**: Detalhes do recurso selecionado

**Para adicionar novo recurso:**
- Clique "Novo" → Preencha formulário → "Salvar"

**Para editar recurso:**
- Selecione na lista → "Editar" → Modifique → "Salvar"

**Para excluir:**
- Selecione na lista → "Excluir" → Confirme

## 📊 Exemplos de Dados no Sistema

### Recursos Pré-cadastrados:
1. **Sistema de Câmeras Principal**
   - Categoria: Dispositivos de Segurança
   - Código: SEC-001
   - Local: Sala de Segurança - Andar 1

2. **Batmóvel Protótipo**
   - Categoria: Veículos  
   - Código: VEH-001
   - Local: Garagem Subterrânea - Nível B3

3. **Scanner Biométrico**
   - Categoria: Dispositivos de Segurança
   - Código: BIO-001
   - Local: Entrada Principal

## 🔧 Personalização e Extensões

### Adicionando Novos Usuários (via código)
```python
# Em services/auth_service.py
auth_service.create_user(
    username="novo_usuario",
    password="senha123", 
    nome_completo="Nome Completo",
    email="email@wayneind.com",
    nivel_acesso_id=2  # 1=funcionario, 2=gerente, 3=admin
)
```

### Adicionando Novas Categorias (via SQL)
```sql
INSERT INTO categorias_recursos (nome, descricao, icone) 
VALUES ('nova_categoria', 'Descrição da categoria', 'icone_nome');
```

### Modificando Cores do Tema
No arquivo `config.py`:
```python
COLORS = {
    'primary': '#1a1a1a',      # Cor principal
    'accent': '#ffd700',       # Cor de destaque (dourado Wayne)
    'success': '#28a745',      # Verde para ações positivas
    # ... outras cores
}
```

## 🐛 Resolução de Problemas

### Erro: "ModuleNotFoundError"
```bash
# Reinstalar dependências
source venv/bin/activate
pip install customtkinter bcrypt --upgrade
```

### Erro: "Database locked"
```bash
# Fechar todas as instâncias da aplicação
pkill -f "python main.py"
```

### Interface não aparece
```bash
# Verificar se tem ambiente gráfico
echo $DISPLAY
# Se vazio, não está em ambiente gráfico
```

### Banco corrompido
```bash
# Deletar banco e recriar
rm data/seguranca_wayne.db
python main.py  # Recria automaticamente
```

## 📈 Próximos Passos de Desenvolvimento

### Funcionalidades Futuras Sugeridas:
1. **Relatórios em PDF** - Exportar dados dos recursos
2. **Backup Automático** - Backup periódico do banco
3. **Logs de Auditoria** - Rastrear todas as ações dos usuários  
4. **Notificações** - Alertas de manutenção de recursos
5. **Importação/Exportação** - CSV/Excel para recursos
6. **Multi-tenancy** - Múltiplas empresas no mesmo sistema
7. **API REST** - Para integração com outros sistemas
8. **Dashboard Avançado** - Gráficos e métricas visuais

### Melhorias Técnicas:
1. **Testes Unitários** - pytest para todas as funções
2. **Logging Estruturado** - Sistema de logs profissional
3. **Configuração Externa** - Arquivo .env para configurações
4. **Criptografia de Banco** - SQLCipher para dados sensíveis
5. **Cache** - Redis para melhor performance
6. **Documentação API** - Sphinx para docs automáticas

## 📞 Suporte Técnico

### Estrutura do Projeto para Debugging:
- **Logs**: Verifique `logs/app.log`
- **Banco**: Arquivo `data/seguranca_wayne.db` 
- **Config**: Modificações em `config.py`
- **Dependências**: `requirements.txt`

### Comandos Úteis para Desenvolvedores:
```bash
# Ativar ambiente
source venv/bin/activate

# Verificar banco SQLite
sqlite3 data/seguranca_wayne.db ".tables"

# Ver estrutura de tabela  
sqlite3 data/seguranca_wayne.db ".schema usuarios"

# Backup do banco
cp data/seguranca_wayne.db data/backup_$(date +%Y%m%d).db
```

---

**Sistema desenvolvido para as Indústrias Wayne Industries** 🦇  
*"Because Gotham's security deserves the best technology"*
