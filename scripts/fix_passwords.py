#!/usr/bin/env python3
"""
Script para corrigir as senhas dos usuários no banco de dados
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from database.connection import db_manager
from utils.security import security

def update_passwords():
    """Atualiza as senhas dos usuários com hashes corretos"""
    
    print("Atualizando senhas dos usuários...")
    
    # Senhas corretas
    users_passwords = [
        ('admin', 'admin123'),
        ('gerente1', 'gerente123'), 
        ('func1', 'func123')
    ]
    
    for username, password in users_passwords:
        # Gera hash da senha
        password_hash = security.hash_password(password)
        
        # Atualiza no banco
        query = "UPDATE usuarios SET password_hash = ? WHERE username = ?"
        rows_affected = db_manager.execute_command(query, (password_hash, username))
        
        if rows_affected > 0:
            print(f"✅ Senha atualizada para usuário: {username}")
        else:
            print(f"❌ Erro ao atualizar usuário: {username}")
    
    print("\n=== Usuários de teste ===")
    print("👨‍💼 admin / admin123 (Administrador)")
    print("👩‍💼 gerente1 / gerente123 (Gerente)")  
    print("👤 func1 / func123 (Funcionário)")
    print("\nSenhas atualizadas com sucesso! Tente fazer login novamente.")

if __name__ == "__main__":
    update_passwords()
