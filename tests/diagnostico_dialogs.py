#!/usr/bin/env python3
"""
Diagnóstico completo do sistema de diálogos
"""

import sys
import os

print("=== DIAGNÓSTICO DO SISTEMA DE DIÁLOGOS ===")

# 1. Verificar importações
print("\n1. Verificando importações...")
try:
    import tkinter as tk
    from tkinter import messagebox
    print("✓ tkinter e messagebox importados com sucesso")
except ImportError as e:
    print(f"✗ Erro ao importar tkinter: {e}")
    sys.exit(1)

# 2. Verificar importações customizadas
print("\n2. Verificando componentes customizados...")
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    from gui.components import show_error_dialog, show_info_dialog, ConfirmDialog
    print("✓ Componentes customizados importados com sucesso")
except ImportError as e:
    print(f"✗ Erro ao importar componentes: {e}")
    sys.exit(1)

# 3. Verificar funcionalidade básica
print("\n3. Testando funcionalidade básica...")

def test_basic_functionality():
    # Criar janela invisível
    root = tk.Tk()
    root.withdraw()
    
    print("   - Testando messagebox nativo...")
    try:
        # Este deve funcionar sempre
        result = messagebox.askquestion("Teste Básico", "Os diálogos nativos funcionam?")
        print(f"   ✓ Messagebox nativo funcionou. Resultado: {result}")
    except Exception as e:
        print(f"   ✗ Erro no messagebox nativo: {e}")
        return False
    
    print("   - Testando componentes customizados...")
    try:
        # Testar componente customizado
        show_info_dialog(root, "Teste Customizado", "Este é um teste dos componentes customizados.")
        print("   ✓ Componentes customizados funcionaram")
    except Exception as e:
        print(f"   ✗ Erro nos componentes customizados: {e}")
        return False
    
    print("   - Testando diálogo de confirmação...")
    try:
        dialog = ConfirmDialog(root, "Teste Confirmação", "Este diálogo de confirmação funciona?")
        print(f"   ✓ Diálogo de confirmação funcionou. Resultado: {dialog.result}")
    except Exception as e:
        print(f"   ✗ Erro no diálogo de confirmação: {e}")
        return False
    
    root.destroy()
    return True

# 4. Executar teste
if test_basic_functionality():
    print("\n4. RESULTADO: ✓ Todos os diálogos estão funcionando corretamente!")
    print("\nOs diálogos devem estar aparecendo com:")
    print("- Títulos visíveis")
    print("- Conteúdo legível")
    print("- Botões funcionais")
else:
    print("\n4. RESULTADO: ✗ Há problemas com os diálogos.")

print("\n5. Informações do sistema:")
print(f"   - Python: {sys.version}")
print(f"   - Tkinter: {tk.TkVersion}")
print(f"   - Sistema: {os.name}")

print("\n=== FIM DO DIAGNÓSTICO ===")
