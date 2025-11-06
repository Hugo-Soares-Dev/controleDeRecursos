#!/usr/bin/env python3
"""
Teste básico e direto dos diálogos nativos do tkinter
"""

import tkinter as tk
from tkinter import messagebox

def test_native_dialogs():
    """Testa diálogos nativos do tkinter diretamente"""
    print("=== TESTE DIRETO DOS DIÁLOGOS NATIVOS ===")
    
    # Cria uma janela root (necessária para messageboxes)
    root = tk.Tk()
    root.withdraw()  # Esconde a janela principal
    
    print("1. Testando messagebox.showerror...")
    messagebox.showerror("Erro de Teste", "Esta é uma mensagem de erro.\nVerifique se está visível!")
    
    print("2. Testando messagebox.showinfo...")
    messagebox.showinfo("Sucesso", "Operação realizada com sucesso!\nEste texto deve estar visível.")
    
    print("3. Testando messagebox.askyesno...")
    result = messagebox.askyesno("Confirmação", "Você consegue ver esta mensagem?\nClique em 'Sim' se estiver visível.")
    
    if result:
        messagebox.showinfo("Resultado", "Ótimo! Os diálogos estão funcionando corretamente.")
    else:
        messagebox.showerror("Problema", "Parece que há um problema com a visibilidade dos diálogos.")
    
    print("4. Testando messagebox.showwarning...")
    messagebox.showwarning("Aviso", "Este é um diálogo de aviso.\nTexto deve estar legível.")
    
    root.destroy()
    print("Teste concluído!")

if __name__ == "__main__":
    test_native_dialogs()
