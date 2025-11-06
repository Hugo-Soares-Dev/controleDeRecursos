#!/usr/bin/env python3
"""
Script para verificar e testar o login dos usuários
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from services.auth_service import auth_service

def test_login():
    """Testa o login de todos os usuários"""
    
    print("🔐 TESTE DE LOGIN - Sistema Wayne Industries\n")
    
    test_users = [
        ('admin', 'admin123', '👨‍💼 Administrador'),
        ('gerente1', 'gerente123', '👩‍💼 Gerente'),
        ('func1', 'func123', '👤 Funcionário')
    ]
    
    print("Testando credenciais...")
    print("=" * 60)
    
    all_working = True
    
    for username, password, description in test_users:
        try:
            user = auth_service.authenticate(username, password)
            
            if user:
                print(f"✅ {description}")
                print(f"   Usuário: {username}")
                print(f"   Senha: {password}")
                print(f"   Nome: {user.nome_completo}")
                print(f"   Nível: {user.nivel_acesso.nome}")
                print(f"   Status: Login funcionando!")
            else:
                print(f"❌ {description}")
                print(f"   Usuário: {username}")
                print(f"   Senha: {password}")
                print(f"   Status: FALHA NO LOGIN!")
                all_working = False
                
        except Exception as e:
            print(f"❌ {description}")
            print(f"   Erro: {str(e)}")
            all_working = False
            
        print("-" * 40)
    
    if all_working:
        print("\n🎉 SUCESSO! Todos os logins estão funcionando!")
        print("\n📱 Para testar a aplicação:")
        print("   1. Execute: ./run.sh")
        print("   2. Use qualquer uma das credenciais acima")
        print("   3. Explore as funcionalidades baseadas no nível de acesso")
    else:
        print("\n⚠️  ATENÇÃO! Alguns logins não estão funcionando.")
        print("   Execute novamente a aplicação para recriar o banco:")
        print("   rm data/seguranca_wayne.db && ./run.sh")

if __name__ == "__main__":
    test_login()
