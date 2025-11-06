#!/usr/bin/env python3
"""
Teste simples dos diálogos - Versão com fundo branco FORÇADO
"""
try:
    import customtkinter as ctk
    import sys
    import os
    
    # Adiciona o diretório do projeto ao path
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    
    from gui.components import show_info_dialog, show_error_dialog, ConfirmDialog
    
    def main():
        # Cria janela principal
        root = ctk.CTk()
        root.title("Teste de Diálogos - Fundo Branco Forçado")
        root.geometry("450x350")
        root.configure(fg_color="white")
        
        # Frame principal
        main_frame = ctk.CTkFrame(root, fg_color="white", border_width=2, border_color="gray")
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Título
        title_label = ctk.CTkLabel(
            main_frame, 
            text="🧪 TESTE DE DIÁLOGOS CORRIGIDOS", 
            font=('Arial', 16, 'bold'),
            text_color="black",
            fg_color="white"
        )
        title_label.pack(pady=20)
        
        # Subtítulo
        subtitle_label = ctk.CTkLabel(
            main_frame, 
            text="Agora TODOS os diálogos têm fundo BRANCO sólido\ncom texto PRETO para máxima visibilidade!", 
            font=('Arial', 12),
            text_color="black",
            fg_color="white",
            justify='center'
        )
        subtitle_label.pack(pady=10)
        
        def test_success():
            show_info_dialog(root, "Teste Sucesso", "✅ OPERAÇÃO REALIZADA COM SUCESSO!\n\nEste diálogo agora tem:\n• Fundo BRANCO sólido\n• Texto PRETO legível\n• Borda cinza para definição")
        
        def test_error():
            show_error_dialog(root, "Teste Erro", "❌ ERRO DURANTE A OPERAÇÃO!\n\nEste diálogo agora tem:\n• Fundo BRANCO sólido\n• Texto PRETO legível\n• Botão vermelho destacado")
        
        def test_confirm():
            dialog = ConfirmDialog(root, "Teste Confirmação", "⚠️ TEM CERTEZA QUE DESEJA CONTINUAR?\n\nEsta é uma operação irreversível!\n\nVerifique se consegue ver este texto claramente.")
            dialog.wait_window()
            
            if dialog.result:
                show_info_dialog(root, "Resultado", "✅ Você clicou em 'SIM'\n\nA confirmação funcionou!")
            else:
                show_info_dialog(root, "Resultado", "❌ Você clicou em 'CANCELAR'\n\nA confirmação funcionou!")
        
        # Botões de teste com cores básicas
        success_btn = ctk.CTkButton(
            main_frame, 
            text="🟢 Testar SUCESSO", 
            command=test_success, 
            fg_color="green",
            text_color="white",
            font=('Arial', 12, 'bold'),
            height=40
        )
        success_btn.pack(pady=8)
        
        error_btn = ctk.CTkButton(
            main_frame, 
            text="🔴 Testar ERRO", 
            command=test_error, 
            fg_color="red",
            text_color="white",
            font=('Arial', 12, 'bold'),
            height=40
        )
        error_btn.pack(pady=8)
        
        confirm_btn = ctk.CTkButton(
            main_frame, 
            text="⚠️ Testar CONFIRMAÇÃO", 
            command=test_confirm, 
            fg_color="orange",
            text_color="white",
            font=('Arial', 12, 'bold'),
            height=40
        )
        confirm_btn.pack(pady=8)
        
        quit_btn = ctk.CTkButton(
            main_frame, 
            text="❌ Fechar Teste", 
            command=root.quit, 
            fg_color="gray",
            text_color="white",
            font=('Arial', 12, 'bold'),
            height=40
        )
        quit_btn.pack(pady=15)
        
        print("=" * 60)
        print("🧪 TESTE DE DIÁLOGOS COM FUNDO BRANCO INICIADO")
        print("=" * 60)
        print("✅ Correção aplicada: FUNDO BRANCO FORÇADO")
        print("✅ Texto preto sobre fundo branco")
        print("✅ Bordas para definição visual")
        print("✅ Cores básicas (red, green, orange, gray)")
        print("\n🎯 Teste cada tipo de diálogo:")
        print("   1. Clique em 'Testar SUCESSO' - deve aparecer VERDE")
        print("   2. Clique em 'Testar ERRO' - deve aparecer VERMELHO")  
        print("   3. Clique em 'Testar CONFIRMAÇÃO' - deve aparecer LARANJA")
        print("\n💡 TODOS devem ter texto PRETO LEGÍVEL!")
        print("=" * 60)
        
        root.mainloop()
        
        print("🏁 Teste finalizado!")
    
    if __name__ == "__main__":
        main()
        
except ImportError as e:
    print(f"❌ Erro de importação: {e}")
    print("Execute: pip install customtkinter")
except Exception as e:
    print(f"❌ Erro: {e}")
    import traceback
    traceback.print_exc()
