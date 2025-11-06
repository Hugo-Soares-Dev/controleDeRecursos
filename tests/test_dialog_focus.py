#!/usr/bin/env python3
"""
Teste específico para verificar se os diálogos aparecem na frente
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import tkinter as tk
from gui.components import show_error_dialog, show_info_dialog, ConfirmDialog

def test_dialog_focus():
    """Testa se os diálogos aparecem na frente"""
    print("=== TESTE DE FOCO DOS DIÁLOGOS ===")
    
    # Cria janela principal
    root = tk.Tk()
    root.title("Wayne Industries - Teste de Foco")
    root.geometry("600x400")
    root.configure(bg='#1a1a1a')
    
    # Frame principal
    main_frame = tk.Frame(root, bg='#1a1a1a')
    main_frame.pack(expand=True, fill='both', padx=20, pady=20)
    
    # Título
    title_label = tk.Label(
        main_frame, 
        text="TESTE DE FOCO DOS DIÁLOGOS", 
        font=('Arial', 16, 'bold'),
        fg='#FFD700',
        bg='#1a1a1a'
    )
    title_label.pack(pady=20)
    
    # Instruções
    instructions = tk.Label(
        main_frame,
        text="Esta janela ficará visível. Os diálogos devem aparecer NA FRENTE desta janela.\nSe aparecerem atrás, o problema persiste.",
        font=('Arial', 12),
        fg='white',
        bg='#1a1a1a',
        wraplength=500,
        justify='center'
    )
    instructions.pack(pady=10)
    
    def test_error():
        """Testa diálogo de erro"""
        print("Testando diálogo de erro - deve aparecer NA FRENTE")
        show_error_dialog(root, "Erro de Teste", "Este diálogo deve aparecer NA FRENTE da janela principal.\n\nSe estiver vendo esta mensagem, o problema foi resolvido!")
    
    def test_info():
        """Testa diálogo de informação"""
        print("Testando diálogo de info - deve aparecer NA FRENTE")
        show_info_dialog(root, "Sucesso", "Este diálogo deve aparecer NA FRENTE da janela principal.\n\nPerfeito! O foco está funcionando!")
    
    def test_confirm():
        """Testa diálogo de confirmação"""
        print("Testando diálogo de confirmação - deve aparecer NA FRENTE")
        dialog = ConfirmDialog(root, "Confirmação", "Este diálogo deve aparecer NA FRENTE.\n\nOs diálogos estão funcionando corretamente?")
        
        if dialog.result:
            show_info_dialog(root, "Ótimo!", "Excelente! Os diálogos estão aparecendo na frente!")
        else:
            show_error_dialog(root, "Problema", "Parece que ainda há problemas com o foco dos diálogos.")
    
    def create_background_window():
        """Cria uma segunda janela para simular sobreposição"""
        bg_window = tk.Toplevel(root)
        bg_window.title("Janela de Fundo")
        bg_window.geometry("400x300+700+100")
        bg_window.configure(bg='#2C5282')
        
        label = tk.Label(
            bg_window,
            text="JANELA DE FUNDO\n\nOs diálogos devem aparecer\nNA FRENTE desta janela",
            font=('Arial', 14, 'bold'),
            fg='white',
            bg='#2C5282'
        )
        label.pack(expand=True)
        
        bg_window.attributes('-topmost', False)  # Garante que não fica sempre no topo
    
    # Botões de teste
    button_style = {
        'font': ('Arial', 11, 'bold'),
        'bg': '#2C5282',
        'fg': '#FFD700',
        'relief': 'raised',
        'bd': 2,
        'cursor': 'hand2',
        'width': 30
    }
    
    tk.Button(main_frame, text="1. Criar Janela de Fundo", command=create_background_window, **button_style).pack(pady=5)
    tk.Button(main_frame, text="2. Testar Diálogo de Erro", command=test_error, **button_style).pack(pady=5)
    tk.Button(main_frame, text="3. Testar Diálogo de Sucesso", command=test_info, **button_style).pack(pady=5)
    tk.Button(main_frame, text="4. Testar Diálogo de Confirmação", command=test_confirm, **button_style).pack(pady=5)
    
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
        cursor='hand2',
        width=30
    ).pack(pady=20)
    
    # Instruções finais
    final_instructions = tk.Label(
        main_frame,
        text="TESTE:\n1. Clique em 'Criar Janela de Fundo'\n2. Teste os diálogos\n3. Verifique se aparecem NA FRENTE de todas as janelas",
        font=('Arial', 10),
        fg='#FFD700',
        bg='#1a1a1a',
        justify='left'
    )
    final_instructions.pack(pady=10)
    
    print("Janela de teste criada.")
    print("Siga as instruções na tela para testar o foco dos diálogos.")
    
    # Traz janela para frente inicialmente
    root.lift()
    root.attributes('-topmost', True)
    root.after(1000, lambda: root.attributes('-topmost', False))
    
    root.mainloop()

if __name__ == "__main__":
    test_dialog_focus()
