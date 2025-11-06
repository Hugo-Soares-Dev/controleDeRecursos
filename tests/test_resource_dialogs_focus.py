#!/usr/bin/env python3
"""
Teste específico para o problema dos diálogos atrás da janela de recursos
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import tkinter as tk
import customtkinter as ctk
from gui.components import show_error_dialog, show_info_dialog, ConfirmDialog
from config import COLORS

def test_resource_dialogs():
    """Simula a janela de gerenciamento de recursos e testa os diálogos"""
    print("=== TESTE ESPECÍFICO - DIÁLOGOS DA JANELA DE RECURSOS ===")
    
    # Configurar CustomTkinter
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")
    
    # Criar janela que simula o gerenciamento de recursos
    root = ctk.CTk()
    root.title("Wayne Industries - Gerenciamento de Recursos")
    root.geometry("1000x700")
    root.configure(fg_color=COLORS['dark'])
    
    # Header
    header_frame = ctk.CTkFrame(root, height=60, fg_color=COLORS['primary'])
    header_frame.pack(fill='x', padx=10, pady=(10, 0))
    header_frame.pack_propagate(False)
    
    title_label = ctk.CTkLabel(
        header_frame,
        text="GERENCIAMENTO DE RECURSOS - TESTE DE DIÁLOGOS",
        font=('Arial', 18, 'bold'),
        text_color=COLORS['accent']
    )
    title_label.pack(pady=15)
    
    # Frame principal
    main_frame = ctk.CTkFrame(root)
    main_frame.pack(fill='both', expand=True, padx=10, pady=10)
    
    # Instruções
    instructions = ctk.CTkLabel(
        main_frame,
        text="Esta janela simula o gerenciamento de recursos.\nTeste os diálogos abaixo - eles DEVEM aparecer NA FRENTE desta janela.",
        font=('Arial', 14),
        text_color=COLORS['accent']
    )
    instructions.pack(pady=20)
    
    # Frame para botões de teste
    buttons_frame = ctk.CTkFrame(main_frame)
    buttons_frame.pack(pady=20, padx=20, fill='x')
    
    def test_error():
        """Testa diálogo de erro"""
        print("Testando diálogo de erro...")
        show_error_dialog(root, "Erro de Validação", "Campo 'Nome' é obrigatório!\n\nEste diálogo deve aparecer NA FRENTE da janela de recursos.")
    
    def test_success():
        """Testa diálogo de sucesso"""
        print("Testando diálogo de sucesso...")
        show_info_dialog(root, "Sucesso", "Recurso criado com sucesso!\n\nEste diálogo deve aparecer NA FRENTE da janela de recursos.")
    
    def test_confirm_delete():
        """Testa diálogo de confirmação de exclusão (o problemático)"""
        print("Testando diálogo de confirmação (PROBLEMÁTICO)...")
        dialog = ConfirmDialog(
            root,
            "Confirmar Exclusão",
            "Tem certeza que deseja excluir o recurso 'Servidor Principal'?\n\nEsta ação não pode ser desfeita.\n\nEste é o diálogo que estava aparecendo ATRÁS da janela."
        )
        
        if dialog.result:
            show_info_dialog(root, "Excluído", "Recurso excluído com sucesso!")
        else:
            show_info_dialog(root, "Cancelado", "Exclusão cancelada pelo usuário.")
    
    def test_confirm_save():
        """Testa diálogo de confirmação de salvamento"""
        print("Testando diálogo de confirmação de salvamento...")
        dialog = ConfirmDialog(
            root,
            "Confirmar Salvamento",
            "Deseja salvar as alterações no recurso?\n\nEste diálogo deve aparecer NA FRENTE."
        )
        
        if dialog.result:
            show_info_dialog(root, "Salvo", "Alterações salvas com sucesso!")
        else:
            show_info_dialog(root, "Não Salvo", "Alterações não foram salvas.")
    
    # Botões de teste
    button_config = {
        'font': ('Arial', 12, 'bold'),
        'height': 40,
        'fg_color': COLORS['primary'],
        'hover_color': COLORS['secondary'],
        'text_color': COLORS['accent']
    }
    
    ctk.CTkButton(buttons_frame, text="Testar Diálogo de Erro", command=test_error, **button_config).pack(pady=10, padx=20, fill='x')
    ctk.CTkButton(buttons_frame, text="Testar Diálogo de Sucesso", command=test_success, **button_config).pack(pady=10, padx=20, fill='x')
    ctk.CTkButton(buttons_frame, text="⚠️ Testar Confirmação de Exclusão (PROBLEMÁTICO)", command=test_confirm_delete, **button_config).pack(pady=10, padx=20, fill='x')
    ctk.CTkButton(buttons_frame, text="Testar Confirmação de Salvamento", command=test_confirm_save, **button_config).pack(pady=10, padx=20, fill='x')
    
    # Resultado esperado
    result_frame = ctk.CTkFrame(main_frame)
    result_frame.pack(pady=20, padx=20, fill='x')
    
    result_label = ctk.CTkLabel(
        result_frame,
        text="✅ RESULTADO ESPERADO:\n\nTodos os diálogos devem aparecer NA FRENTE desta janela.\nSe algum diálogo aparecer atrás, o problema persiste.",
        font=('Arial', 12),
        text_color=COLORS['success'] if 'success' in COLORS else '#4ADE80'
    )
    result_label.pack(pady=15)
    
    # Botão fechar
    ctk.CTkButton(
        main_frame,
        text="Fechar Teste",
        command=root.quit,
        font=('Arial', 12, 'bold'),
        fg_color='#DC2626',
        hover_color='#B91C1C',
        text_color='white'
    ).pack(pady=20)
    
    print("Janela de teste dos recursos criada.")
    print("Teste especialmente o diálogo de confirmação de exclusão.")
    print("Ele deve aparecer NA FRENTE da janela, não atrás.")
    
    # Garantir que a janela apareça na frente inicialmente
    root.lift()
    root.focus_force()
    
    root.mainloop()

if __name__ == "__main__":
    test_resource_dialogs()
