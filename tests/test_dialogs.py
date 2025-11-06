#!/usr/bin/env python3
"""
Teste simples dos diálogos corrigidos
"""
import tkinter as tk
try:
    import customtkinter as ctk
    from gui.components import show_info_dialog, show_error_dialog
    
    def test_dialogs():
        """Testa os diálogos"""
        # Cria uma janela principal simples
        root = ctk.CTk()
        root.title("Teste de Diálogos")
        root.geometry("300x200")
        
        def test_success():
            show_info_dialog(root, "Teste Sucesso", "Esta é uma mensagem de sucesso para teste!")
        
        def test_error():
            show_error_dialog(root, "Teste Erro", "Esta é uma mensagem de erro para teste!")
        
        # Botões de teste
        success_btn = ctk.CTkButton(root, text="Testar Sucesso", command=test_success)
        success_btn.pack(pady=20)
        
        error_btn = ctk.CTkButton(root, text="Testar Erro", command=test_error)
        error_btn.pack(pady=10)
        
        quit_btn = ctk.CTkButton(root, text="Sair", command=root.quit)
        quit_btn.pack(pady=20)
        
        print("✅ Janela de teste criada!")
        print("Clique nos botões para testar os diálogos.")
        print("As janelas devem aparecer com conteúdo visível.")
        
        root.mainloop()
    
    if __name__ == "__main__":
        test_dialogs()
        
except ImportError as e:
    print("❌ Erro de importação:", e)
    print("Execute: pip install customtkinter")
except Exception as e:
    print("❌ Erro:", e)
