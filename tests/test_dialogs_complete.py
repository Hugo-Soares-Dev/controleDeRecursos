#!/usr/bin/env python3
"""
Teste completo dos diálogos corrigidos
Verifica se todos os tipos de diálogo funcionam corretamente
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import tkinter as tk
from gui.components import show_error_dialog, show_info_dialog, ConfirmDialog

def test_all_dialogs():
    """Testa todos os tipos de diálogo"""
    print("=== TESTE COMPLETO DOS DIÁLOGOS CORRIGIDOS ===")
    
    # Cria janela principal simples
    root = tk.Tk()
    root.title("Teste de Diálogos - Wayne Industries")
    root.geometry("400x300")
    root.configure(bg='#1a1a1a')
    
    # Frame principal
    main_frame = tk.Frame(root, bg='#1a1a1a')
    main_frame.pack(expand=True, fill='both', padx=20, pady=20)
    
    # Título
    title_label = tk.Label(
        main_frame, 
        text="TESTE DE DIÁLOGOS", 
        font=('Arial', 16, 'bold'),
        fg='#FFD700',
        bg='#1a1a1a'
    )
    title_label.pack(pady=20)
    
    def test_error_dialog():
        """Testa diálogo de erro"""
        print("Testando diálogo de erro...")
        show_error_dialog(root, "Erro de Teste", "Esta é uma mensagem de erro de teste.\nVerifique se o conteúdo está visível.")
    
    def test_info_dialog():
        """Testa diálogo de informação"""
        print("Testando diálogo de informação...")
        show_info_dialog(root, "Sucesso", "Operação realizada com sucesso!\nEste é um diálogo de informação.")
    
    def test_confirm_dialog():
        """Testa diálogo de confirmação"""
        print("Testando diálogo de confirmação...")
        dialog = ConfirmDialog(root, "Confirmação", "Você tem certeza que deseja continuar?\nEsta ação não pode ser desfeita.")
        dialog.wait_window()
        
        if dialog.result:
            show_info_dialog(root, "Resultado", "Você escolheu SIM!")
        else:
            show_info_dialog(root, "Resultado", "Você escolheu NÃO!")
    
    def test_user_scenario():
        """Simula cenário real de criação de usuário"""
        print("Simulando cenário de criação de usuário...")
        
        # Simula erro de validação
        show_error_dialog(root, "Erro de Validação", "Campo 'Username' é obrigatório!")
        
        # Simula sucesso após correção
        show_info_dialog(root, "Sucesso", "Usuário criado com sucesso!")
    
    def test_resource_scenario():
        """Simula cenário real de gerenciamento de recurso"""
        print("Simulando cenário de exclusão de recurso...")
        
        # Diálogo de confirmação para exclusão
        dialog = ConfirmDialog(
            root, 
            "Confirmar Exclusão", 
            "Tem certeza que deseja excluir o recurso 'Servidor Principal'?\n\nEsta ação não pode ser desfeita."
        )
        dialog.wait_window()
        
        if dialog.result:
            show_info_dialog(root, "Sucesso", "Recurso excluído com sucesso!")
        else:
            show_info_dialog(root, "Cancelado", "Operação cancelada pelo usuário.")
    
    # Botões de teste
    button_style = {
        'font': ('Arial', 11),
        'bg': '#2C5282',
        'fg': '#FFD700',
        'relief': 'raised',
        'bd': 2,
        'cursor': 'hand2'
    }
    
    tk.Button(main_frame, text="Testar Diálogo de Erro", command=test_error_dialog, **button_style).pack(pady=5, fill='x')
    tk.Button(main_frame, text="Testar Diálogo de Sucesso", command=test_info_dialog, **button_style).pack(pady=5, fill='x')
    tk.Button(main_frame, text="Testar Diálogo de Confirmação", command=test_confirm_dialog, **button_style).pack(pady=5, fill='x')
    tk.Button(main_frame, text="Simular Cenário de Usuário", command=test_user_scenario, **button_style).pack(pady=5, fill='x')
    tk.Button(main_frame, text="Simular Cenário de Recurso", command=test_resource_scenario, **button_style).pack(pady=5, fill='x')
    
    # Botão fechar
    tk.Button(
        main_frame, 
        text="Fechar Teste", 
        command=root.quit,
        font=('Arial', 11, 'bold'),
        bg='#DC2626',
        fg='white',
        relief='raised',
        bd=2,
        cursor='hand2'
    ).pack(pady=20, fill='x')
    
    print("Janela de teste criada. Clique nos botões para testar cada tipo de diálogo.")
    print("Verifique se:")
    print("1. Os diálogos aparecem com títulos E conteúdo visível")
    print("2. O texto está legível (não em branco no fundo branco)")
    print("3. Os botões funcionam corretamente")
    
    root.mainloop()

if __name__ == "__main__":
    test_all_dialogs()
