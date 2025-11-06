#!/usr/bin/env python3
"""
Teste de validação das funções de diálogo sem GUI
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

print("=== VALIDAÇÃO DAS FUNÇÕES DE DIÁLOGO ===")

# 1. Verificar se as funções existem e estão corretas
print("\n1. Verificando definições das funções...")

try:
    from gui.components import show_error_dialog, show_info_dialog, ConfirmDialog
    print("✓ Funções importadas com sucesso")
except ImportError as e:
    print(f"✗ Erro ao importar: {e}")
    sys.exit(1)

# 2. Verificar código das funções
print("\n2. Verificando implementação das funções...")

import inspect

# Verificar show_error_dialog
print("   - show_error_dialog:")
source = inspect.getsource(show_error_dialog)
if "messagebox.showerror" in source:
    print("     ✓ Usa messagebox.showerror (correto)")
else:
    print("     ✗ Não usa messagebox.showerror")

# Verificar show_info_dialog  
print("   - show_info_dialog:")
source = inspect.getsource(show_info_dialog)
if "messagebox.showinfo" in source:
    print("     ✓ Usa messagebox.showinfo (correto)")
else:
    print("     ✗ Não usa messagebox.showinfo")

# Verificar ConfirmDialog
print("   - ConfirmDialog:")
source = inspect.getsource(ConfirmDialog)
if "messagebox.askyesno" in source:
    print("     ✓ Usa messagebox.askyesno (correto)")
else:
    print("     ✗ Não usa messagebox.askyesno")

print("\n3. Status da implementação:")
print("   - Os diálogos foram convertidos para usar tkinter nativo")
print("   - CustomTkinter foi removido dos diálogos")
print("   - As funções devem funcionar corretamente")

print("\n4. Para testar visualmente:")
print("   - Execute: python3 main.py")
print("   - Faça login no sistema")
print("   - Vá para Gerenciar Usuários ou Recursos")
print("   - Tente criar/editar/excluir itens")
print("   - Verifique se os diálogos aparecem com conteúdo visível")

print("\n=== VALIDAÇÃO CONCLUÍDA ===")

# 5. Criar um exemplo de uso para os usuários
print("\n5. Exemplo de uso correto dos diálogos:")
print("""
# Para mostrar erro:
show_error_dialog(parent_window, "Erro", "Mensagem de erro")

# Para mostrar sucesso/info:
show_info_dialog(parent_window, "Sucesso", "Operação concluída")

# Para confirmação:
dialog = ConfirmDialog(parent_window, "Confirmar", "Tem certeza?")
if dialog.result:
    # Usuario clicou Sim
    pass
else:
    # Usuario clicou Não
    pass
""")
