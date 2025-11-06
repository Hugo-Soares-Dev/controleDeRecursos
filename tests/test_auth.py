#!/usr/bin/env python3
"""
Script de teste para verificar o sistema de autenticação
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from services.auth_service import auth_service
from utils.security import security

def test_authentication():
    """Testa o sistema de autenticação"""
    
    print("=== TESTE DO SISTEMA DE AUTENTICAÇÃO ===\n")
    
    # Testa usuários
    test_users = [
        ('admin', 'admin123'),
        ('gerente1', 'gerente123'),
        ('func1', 'func123')
    ]
    
    for username, password in test_users:
        print(f"Testando usuário: {username}")
        try:
            user = auth_service.authenticate(username, password)
            if user:
                print(f"✅ Login OK - {user.nome_completo} ({user.nivel_acesso.nome})")
            else:
                print(f"❌ Login FALHOU")
                
                # Vamos verificar se o usuário existe
                from database.connection import db_manager
                result = db_manager.execute_single(
                    "SELECT username, password_hash FROM usuarios WHERE username = ?", 
                    (username,)
                )
                
                if result:
                    print(f"   Usuário encontrado no banco")
                    stored_hash = result['password_hash']
                    print(f"   Hash armazenado: {stored_hash[:50]}...")
                    
                    # Testa verificação de senha
                    is_valid = security.verify_password(password, stored_hash)
                    print(f"   Verificação de senha: {'✅ OK' if is_valid else '❌ FALHOU'}")
                else:
                    print(f"   ❌ Usuário não encontrado no banco")
                    
        except Exception as e:
            print(f"❌ ERRO: {str(e)}")
            
        print("-" * 50)

if __name__ == "__main__":
    test_authentication()
