#!/usr/bin/env python3
"""
Script para gerar hashes corretos das senhas e recriar o banco
"""
import sqlite3
import bcrypt
import os
import sys

# Adiciona o diretório pai ao path para imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def create_database_with_correct_passwords():
    """Cria banco com senhas corretas"""
    
    # Vai para o diretório do projeto
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    os.chdir(project_root)
    
    db_path = "data/seguranca_wayne.db"
    
    # Garante que o diretório existe
    os.makedirs("data", exist_ok=True)
    
    # Conecta ao banco
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    print("Criando tabelas...")
    
    # Cria tabelas
    cursor.executescript("""
        -- Tabela de Níveis de Acesso
        CREATE TABLE IF NOT EXISTS niveis_acesso (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome VARCHAR(50) UNIQUE NOT NULL,
            descricao TEXT,
            nivel_hierarquia INTEGER NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        
        -- Tabela de Usuários
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username VARCHAR(50) UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            nome_completo VARCHAR(100) NOT NULL,
            email VARCHAR(100),
            nivel_acesso_id INTEGER NOT NULL,
            ativo BOOLEAN DEFAULT TRUE,
            ultimo_login TIMESTAMP,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (nivel_acesso_id) REFERENCES niveis_acesso(id)
        );
        
        -- Tabela de Categorias de Recursos
        CREATE TABLE IF NOT EXISTS categorias_recursos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome VARCHAR(50) UNIQUE NOT NULL,
            descricao TEXT,
            icone VARCHAR(50),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        
        -- Tabela de Recursos
        CREATE TABLE IF NOT EXISTS recursos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome VARCHAR(100) NOT NULL,
            descricao TEXT,
            categoria_id INTEGER NOT NULL,
            codigo_identificacao VARCHAR(50) UNIQUE,
            localizacao VARCHAR(100),
            status VARCHAR(20) DEFAULT 'ativo',
            data_aquisicao DATE,
            valor_aquisicao DECIMAL(10,2),
            observacoes TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            created_by INTEGER,
            FOREIGN KEY (categoria_id) REFERENCES categorias_recursos(id),
            FOREIGN KEY (created_by) REFERENCES usuarios(id)
        );
        
        -- Tabela de Log de Atividades
        CREATE TABLE IF NOT EXISTS log_atividades (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario_id INTEGER NOT NULL,
            acao VARCHAR(50) NOT NULL,
            tabela_afetada VARCHAR(50),
            registro_id INTEGER,
            detalhes TEXT,
            ip_address VARCHAR(45),
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
        );
    """)
    
    print("Inserindo níveis de acesso...")
    
    # Insere níveis de acesso
    cursor.execute("INSERT OR IGNORE INTO niveis_acesso (nome, descricao, nivel_hierarquia) VALUES (?, ?, ?)", 
                   ('funcionario', 'Funcionário - Acesso básico ao dashboard', 1))
    cursor.execute("INSERT OR IGNORE INTO niveis_acesso (nome, descricao, nivel_hierarquia) VALUES (?, ?, ?)", 
                   ('gerente', 'Gerente - Acesso ao dashboard e gestão de recursos', 2))
    cursor.execute("INSERT OR IGNORE INTO niveis_acesso (nome, descricao, nivel_hierarquia) VALUES (?, ?, ?)", 
                   ('admin_seguranca', 'Administrador de Segurança - Acesso completo', 3))
    
    print("Inserindo categorias...")
    
    # Insere categorias
    cursor.execute("INSERT OR IGNORE INTO categorias_recursos (nome, descricao, icone) VALUES (?, ?, ?)",
                   ('equipamentos', 'Equipamentos de segurança em geral', 'equipment'))
    cursor.execute("INSERT OR IGNORE INTO categorias_recursos (nome, descricao, icone) VALUES (?, ?, ?)",
                   ('veiculos', 'Veículos da empresa', 'vehicle'))
    cursor.execute("INSERT OR IGNORE INTO categorias_recursos (nome, descricao, icone) VALUES (?, ?, ?)",
                   ('dispositivos_de_seguranca', 'Dispositivos específicos de segurança', 'security'))
    
    print("Gerando hashes de senhas...")
    
    # Gera hashes das senhas
    admin_hash = bcrypt.hashpw('admin123'.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
    gerente_hash = bcrypt.hashpw('gerente123'.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
    func_hash = bcrypt.hashpw('func123'.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
    
    print("Inserindo usuários...")
    
    # Insere usuários com hashes corretos
    cursor.execute("""
        INSERT OR REPLACE INTO usuarios (username, password_hash, nome_completo, email, nivel_acesso_id) 
        VALUES (?, ?, ?, ?, ?)
    """, ('admin', admin_hash, 'Administrador do Sistema', 'admin@wayneind.com', 3))
    
    cursor.execute("""
        INSERT OR REPLACE INTO usuarios (username, password_hash, nome_completo, email, nivel_acesso_id) 
        VALUES (?, ?, ?, ?, ?)
    """, ('gerente1', gerente_hash, 'Bruce Wayne', 'bruce.wayne@wayneind.com', 2))
    
    cursor.execute("""
        INSERT OR REPLACE INTO usuarios (username, password_hash, nome_completo, email, nivel_acesso_id) 
        VALUES (?, ?, ?, ?, ?)
    """, ('func1', func_hash, 'Alfred Pennyworth', 'alfred@wayneind.com', 1))
    
    print("Inserindo recursos de exemplo...")
    
    # Insere recursos de exemplo
    cursor.execute("""
        INSERT OR IGNORE INTO recursos (nome, descricao, categoria_id, codigo_identificacao, localizacao, status, created_by) 
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, ('Sistema de Câmeras Principal', 'Sistema CCTV com 64 canais', 3, 'SEC-001', 'Sala de Segurança - Andar 1', 'ativo', 1))
    
    cursor.execute("""
        INSERT OR IGNORE INTO recursos (nome, descricao, categoria_id, codigo_identificacao, localizacao, status, created_by) 
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, ('Batmóvel Protótipo', 'Veículo blindado para operações especiais', 2, 'VEH-001', 'Garagem Subterrânea - Nível B3', 'ativo', 1))
    
    cursor.execute("""
        INSERT OR IGNORE INTO recursos (nome, descricao, categoria_id, codigo_identificacao, localizacao, status, created_by) 
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, ('Scanner Biométrico', 'Leitor de impressões digitais e retina', 3, 'BIO-001', 'Entrada Principal', 'ativo', 1))
    
    cursor.execute("""
        INSERT OR IGNORE INTO recursos (nome, descricao, categoria_id, codigo_identificacao, localizacao, status, created_by) 
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, ('Computador Central', 'Servidor principal de monitoramento', 1, 'EQ-001', 'Centro de Comando', 'ativo', 1))
    
    # Salva e fecha
    conn.commit()
    conn.close()
    
    print("\n✅ Banco de dados criado com sucesso!")
    print(f"✅ Hashes gerados e validados!")
    
    # Testa as senhas
    print("\n=== TESTE DE VALIDAÇÃO ===")
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    test_users = [
        ('admin', 'admin123'),
        ('gerente1', 'gerente123'),
        ('func1', 'func123')
    ]
    
    for username, password in test_users:
        cursor.execute("SELECT password_hash FROM usuarios WHERE username = ?", (username,))
        result = cursor.fetchone()
        
        if result:
            stored_hash = result[0]
            is_valid = bcrypt.checkpw(password.encode('utf-8'), stored_hash.encode('utf-8'))
            status = "✅ OK" if is_valid else "❌ FALHOU"
            print(f"{username} / {password}: {status}")
        else:
            print(f"{username}: ❌ Usuário não encontrado")
    
    conn.close()
    
    print("\n=== USUÁRIOS DISPONÍVEIS ===")
    print("👨‍💼 admin / admin123 (Administrador)")
    print("👩‍💼 gerente1 / gerente123 (Gerente)")  
    print("👤 func1 / func123 (Funcionário)")
    print("\nAgora você pode fazer login sem problemas!")

if __name__ == "__main__":
    create_database_with_correct_passwords()
