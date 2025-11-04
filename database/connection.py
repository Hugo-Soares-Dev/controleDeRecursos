"""
Gerenciamento de conexão com o banco de dados SQLite
"""
import sqlite3
import os
from contextlib import contextmanager
from config import DATABASE_PATH


class DatabaseManager:
    """Gerenciador de conexão com o banco SQLite"""
    
    def __init__(self):
        self.db_path = DATABASE_PATH
        self._ensure_data_directory()
        self._initialize_database()
    
    def _ensure_data_directory(self):
        """Garante que o diretório de dados existe"""
        data_dir = os.path.dirname(self.db_path)
        if not os.path.exists(data_dir):
            os.makedirs(data_dir)
    
    def _initialize_database(self):
        """Inicializa o banco de dados com o schema e dados corretos"""
        import bcrypt
        
        with self.get_connection() as conn:
            # Cria tabelas básicas
            conn.executescript("""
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
            
            # Insere dados básicos
            cursor = conn.cursor()
            
            # Níveis de acesso
            cursor.execute("INSERT OR IGNORE INTO niveis_acesso (nome, descricao, nivel_hierarquia) VALUES (?, ?, ?)", 
                          ('funcionario', 'Funcionário - Acesso básico ao dashboard', 1))
            cursor.execute("INSERT OR IGNORE INTO niveis_acesso (nome, descricao, nivel_hierarquia) VALUES (?, ?, ?)", 
                          ('gerente', 'Gerente - Acesso ao dashboard e gestão de recursos', 2))
            cursor.execute("INSERT OR IGNORE INTO niveis_acesso (nome, descricao, nivel_hierarquia) VALUES (?, ?, ?)", 
                          ('admin_seguranca', 'Administrador de Segurança - Acesso completo', 3))
            
            # Categorias
            cursor.execute("INSERT OR IGNORE INTO categorias_recursos (nome, descricao, icone) VALUES (?, ?, ?)",
                          ('equipamentos', 'Equipamentos de segurança em geral', 'equipment'))
            cursor.execute("INSERT OR IGNORE INTO categorias_recursos (nome, descricao, icone) VALUES (?, ?, ?)",
                          ('veiculos', 'Veículos da empresa', 'vehicle'))
            cursor.execute("INSERT OR IGNORE INTO categorias_recursos (nome, descricao, icone) VALUES (?, ?, ?)",
                          ('dispositivos_de_seguranca', 'Dispositivos específicos de segurança', 'security'))
            
            # Verifica se já existem usuários
            cursor.execute("SELECT COUNT(*) FROM usuarios")
            user_count = cursor.fetchone()[0]
            
            if user_count == 0:
                print("Criando usuários com senhas corretas...")
                
                # Gera hashes das senhas
                admin_hash = bcrypt.hashpw('admin123'.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
                gerente_hash = bcrypt.hashpw('gerente123'.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
                func_hash = bcrypt.hashpw('func123'.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
                
                # Insere usuários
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
                
                print("✅ Usuários criados: admin/admin123, gerente1/gerente123, func1/func123")
            
            # Recursos de exemplo
            cursor.execute("SELECT COUNT(*) FROM recursos")
            resource_count = cursor.fetchone()[0]
            
            if resource_count == 0:
                cursor.execute("""
                    INSERT INTO recursos (nome, descricao, categoria_id, codigo_identificacao, localizacao, status, created_by) 
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                """, ('Sistema de Câmeras Principal', 'Sistema CCTV com 64 canais', 3, 'SEC-001', 'Sala de Segurança - Andar 1', 'ativo', 1))
                
                cursor.execute("""
                    INSERT INTO recursos (nome, descricao, categoria_id, codigo_identificacao, localizacao, status, created_by) 
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                """, ('Batmóvel Protótipo', 'Veículo blindado para operações especiais', 2, 'VEH-001', 'Garagem Subterrânea - Nível B3', 'ativo', 1))
                
                cursor.execute("""
                    INSERT INTO recursos (nome, descricao, categoria_id, codigo_identificacao, localizacao, status, created_by) 
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                """, ('Scanner Biométrico', 'Leitor de impressões digitais e retina', 3, 'BIO-001', 'Entrada Principal', 'ativo', 1))
                
                cursor.execute("""
                    INSERT INTO recursos (nome, descricao, categoria_id, codigo_identificacao, localizacao, status, created_by) 
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                """, ('Computador Central', 'Servidor principal de monitoramento', 1, 'EQ-001', 'Centro de Comando', 'ativo', 1))
            
            conn.commit()
    
    @contextmanager
    def get_connection(self):
        """Context manager para conexões com o banco"""
        conn = None
        try:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row  # Permite acesso por nome da coluna
            yield conn
        except Exception as e:
            if conn:
                conn.rollback()
            raise e
        finally:
            if conn:
                conn.close()
    
    def execute_query(self, query, params=None):
        """Executa uma query SELECT e retorna os resultados"""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            return cursor.fetchall()
    
    def execute_single(self, query, params=None):
        """Executa uma query e retorna um único resultado"""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            return cursor.fetchone()
    
    def execute_command(self, command, params=None):
        """Executa um comando INSERT/UPDATE/DELETE"""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            if params:
                cursor.execute(command, params)
            else:
                cursor.execute(command)
            conn.commit()
            return cursor.rowcount
    
    def execute_command_return_id(self, command, params=None):
        """Executa um comando e retorna o ID do registro inserido"""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            if params:
                cursor.execute(command, params)
            else:
                cursor.execute(command)
            conn.commit()
            return cursor.lastrowid


# Instância singleton do gerenciador de banco
db_manager = DatabaseManager()
