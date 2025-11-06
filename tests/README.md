# 🧪 Testes - Wayne Industries Security System

## 📋 Arquivos de Teste

### 🎯 Testes Principais
- **[test_final.py](./test_final.py)** - Teste completo do sistema (recomendado)
- **[teste_final_completo.py](./teste_final_completo.py)** - Teste alternativo completo

### 🔐 Testes de Autenticação
- **[test_auth.py](./test_auth.py)** - Testa sistema de autenticação
- **[test_login.py](./test_login.py)** - Testa interface de login

### 💬 Testes de Diálogos
- **[test_dialogs_fixed.py](./test_dialogs_fixed.py)** - Testa diálogos corrigidos
- **[test_dialog_focus.py](./test_dialog_focus.py)** - Testa foco dos diálogos
- **[test_native_dialogs.py](./test_native_dialogs.py)** - Testa diálogos nativos
- **[test_dialogs_complete.py](./test_dialogs_complete.py)** - Teste completo de diálogos
- **[test_resource_dialogs_focus.py](./test_resource_dialogs_focus.py)** - Foco em recursos

### 🔍 Diagnóstico e Validação
- **[diagnostico_dialogs.py](./diagnostico_dialogs.py)** - Diagnóstico do sistema
- **[validacao_dialogs.py](./validacao_dialogs.py)** - Validação das correções

### 📜 Testes Legados
- **[test_dialogs.py](./test_dialogs.py)** - Versão antiga dos testes de diálogo

## 🚀 Como Executar os Testes

### Teste Rápido (Recomendado)
```bash
cd /caminho/para/projeto
python3 tests/test_final.py
```

### Teste Completo do Sistema
```bash
python3 tests/teste_final_completo.py
```

### Teste Específico de Diálogos
```bash
python3 tests/test_dialogs_fixed.py
```

### Diagnóstico do Sistema
```bash
python3 tests/diagnostico_dialogs.py
```

## 📊 Interpretação dos Resultados

### ✅ Sucesso
- Todos os testes passaram
- Sistema funcionando corretamente
- Pronto para uso em produção

### ❌ Falha
- Um ou mais testes falharam
- Verifique os logs de erro
- Consulte a documentação de troubleshooting

## 🔧 Desenvolvimento

Para adicionar novos testes:
1. Crie um arquivo `test_*.py` nesta pasta
2. Siga o padrão dos testes existentes
3. Adicione documentação aqui
4. Execute e valide o teste

## 📞 Suporte

Se os testes estiverem falhando, verifique:
1. Dependências instaladas (`pip install -r requirements.txt`)
2. Banco de dados inicializado (`python3 scripts/setup_database.py`)
3. Permissões de arquivo adequadas
4. Documentação de troubleshooting em `docs/`
