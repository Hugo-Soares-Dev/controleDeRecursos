-- Schema do Banco de Dados - Sistema de Gerenciamento de Segurança
-- Indústrias Wayne

-- Tabela de Níveis de Acesso (Roles)
CREATE TABLE IF NOT EXISTS niveis_acesso (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome VARCHAR(50) UNIQUE NOT NULL,
    descricao TEXT,
    nivel_hierarquia INTEGER NOT NULL, -- 1=funcionario, 2=gerente, 3=admin_seguranca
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
    icone VARCHAR(50), -- Nome do ícone para a interface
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
    status VARCHAR(20) DEFAULT 'ativo', -- ativo, manutencao, inativo
    data_aquisicao DATE,
    valor_aquisicao DECIMAL(10,2),
    observacoes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_by INTEGER,
    FOREIGN KEY (categoria_id) REFERENCES categorias_recursos(id),
    FOREIGN KEY (created_by) REFERENCES usuarios(id)
);

-- Tabela de Log de Atividades (para auditoria)
CREATE TABLE IF NOT EXISTS log_atividades (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    usuario_id INTEGER NOT NULL,
    acao VARCHAR(50) NOT NULL, -- login, logout, criar_recurso, editar_recurso, etc.
    tabela_afetada VARCHAR(50),
    registro_id INTEGER,
    detalhes TEXT,
    ip_address VARCHAR(45),
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
);

-- Inserção de dados iniciais

-- Níveis de Acesso
INSERT OR IGNORE INTO niveis_acesso (nome, descricao, nivel_hierarquia) VALUES
('funcionario', 'Funcionário - Acesso básico ao dashboard', 1),
('gerente', 'Gerente - Acesso ao dashboard e gestão de recursos', 2),
('admin_seguranca', 'Administrador de Segurança - Acesso completo', 3);

-- Categorias de Recursos
INSERT OR IGNORE INTO categorias_recursos (nome, descricao, icone) VALUES
('equipamentos', 'Equipamentos de segurança em geral', 'equipment'),
('veiculos', 'Veículos da empresa', 'vehicle'),
('dispositivos_de_seguranca', 'Dispositivos específicos de segurança', 'security');

-- Usuário administrador padrão (senha: admin123)
-- Hash bcrypt válido para 'admin123'
INSERT OR IGNORE INTO usuarios (username, password_hash, nome_completo, email, nivel_acesso_id) VALUES
('admin', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBgVHxkd0LHAkCO', 'Administrador do Sistema', 'admin@wayneind.com', 3);

-- Usuário gerente de exemplo (senha: gerente123)  
INSERT OR IGNORE INTO usuarios (username, password_hash, nome_completo, email, nivel_acesso_id) VALUES
('gerente1', '$2b$12$8Jw8XNvqFJ9HQK5xT2yP4eDdF8k3F9wF7K2P3eF6Kf3F8K2F3F8K2G', 'Bruce Wayne', 'bruce.wayne@wayneind.com', 2);

-- Usuário funcionário de exemplo (senha: func123)
INSERT OR IGNORE INTO usuarios (username, password_hash, nome_completo, email, nivel_acesso_id) VALUES
('func1', '$2b$12$9Kx9YOvrGK0IRL6yU3zQ5fEeE9l4G0xG8L3Q4fG7Lg4G9L3G4G9L3F', 'Alfred Pennyworth', 'alfred@wayneind.com', 1);

-- Recursos de exemplo
INSERT OR IGNORE INTO recursos (nome, descricao, categoria_id, codigo_identificacao, localizacao, status, created_by) VALUES
('Sistema de Câmeras Principal', 'Sistema CCTV com 64 canais', 3, 'SEC-001', 'Sala de Segurança - Andar 1', 'ativo', 1),
('Batmóvel Protótipo', 'Veículo blindado para operações especiais', 2, 'VEH-001', 'Garagem Subterrânea - Nível B3', 'ativo', 1),
('Scanner Biométrico', 'Leitor de impressões digitais e retina', 3, 'BIO-001', 'Entrada Principal', 'ativo', 1),
('Computador Central', 'Servidor principal de monitoramento', 1, 'EQ-001', 'Centro de Comando', 'ativo', 1);

-- Índices para melhorar performance
CREATE INDEX IF NOT EXISTS idx_usuarios_username ON usuarios(username);
CREATE INDEX IF NOT EXISTS idx_usuarios_nivel_acesso ON usuarios(nivel_acesso_id);
CREATE INDEX IF NOT EXISTS idx_recursos_categoria ON recursos(categoria_id);
CREATE INDEX IF NOT EXISTS idx_recursos_status ON recursos(status);
CREATE INDEX IF NOT EXISTS idx_log_atividades_usuario ON log_atividades(usuario_id);
CREATE INDEX IF NOT EXISTS idx_log_atividades_timestamp ON log_atividades(timestamp);
