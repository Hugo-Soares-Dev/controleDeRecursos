#!/usr/bin/env python3
"""
Script para recriar o banco de dados com senhas corretas
"""
import sys
import os
import sqlite3
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from utils.security import security

def recreate_database():
    """Recria o banco de dados com senhas corretas"""
    
    db_path = "data/seguranca_wayne.db"
    
    print("Recriando banco de dados...")
    
    # Remove banco antigo se existir
    if os.path.exists(db_path):
        os.remove(db_path)
        print("Banco antigo removido")
    
    # Cria conexão
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    print("Criando tabelas...")
    
    # Lê e executa o schema
    with open('database/schema.sql', 'r', encoding='utf-8') as f:
        schema_sql = f.read()
    
    cursor.executescript(schema_sql)
    
    # Gera hashes corretos das senhas
    admin_hash = security.hash_password('admin123')
    gerente_hash = security.hash_password('gerente123') 
    func_hash = security.hash_password('func123')
    
    print("Inserindo usuários com senhas corretas...")
    
    # Remove usuários antigos e insere novos com hashes corretos
    cursor.execute("DELETE FROM usuarios")
    
    cursor.execute("""
        INSERT INTO usuarios (username, password_hash, nome_completo, email, nivel_acesso_id) 
        VALUES (?, ?, ?, ?, ?)
    """, ('admin', admin_hash, 'Administrador do Sistema', 'admin@wayneind.com', 3))
    
    cursor.execute("""
        INSERT INTO usuarios (username, password_hash, nome_completo, email, nivel_acesso_id) 
        VALUES (?, ?, ?, ?, ?)
    """, ('gerente1', gerente_hash, 'Bruce Wayne', 'bruce.wayne@wayneind.com', 2))
    
    cursor.execute("""
        INSERT INTO usuarios (username, password_hash, nome_completo, email, nivel_acesso_id) 
        VALUES (?, ?, ?, ?, ?)
    """, ('func1', func_hash, 'Alfred Pennyworth', 'alfred@wayneind.com', 1))
    
    conn.commit()
    conn.close()
    
    print("\n✅ Banco de dados recriado com sucesso!")
    print("\n=== Usuários disponíveis ===")
    print("👨‍💼 admin / admin123 (Administrador)")
    print("👩‍💼 gerente1 / gerente123 (Gerente)")  
    print("👤 func1 / func123 (Funcionário)")
    print("\nAgora você pode fazer login!")

if __name__ == "__main__":
    recreate_database()
