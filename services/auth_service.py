"""
Serviços de autenticação e gestão de usuários
"""
from datetime import datetime
from typing import Optional
from database.connection import db_manager
from database.models import Usuario, NivelAcesso
from utils.security import security


class AuthService:
    """Serviço de autenticação"""
    
    def authenticate(self, username: str, password: str) -> Optional[Usuario]:
        """Autentica um usuário e retorna os dados se válido"""
        # Busca usuário no banco
        query = """
            SELECT u.*, na.nome as nivel_nome, na.descricao as nivel_descricao, 
                   na.nivel_hierarquia
            FROM usuarios u 
            JOIN niveis_acesso na ON u.nivel_acesso_id = na.id 
            WHERE u.username = ? AND u.ativo = 1
        """
        
        result = db_manager.execute_single(query, (username,))
        
        if not result:
            return None
        
        # Verifica a senha
        if not security.verify_password(password, result['password_hash']):
            return None
        
        # Atualiza último login
        self._update_last_login(result['id'])
        
        # Cria objeto Usuario
        nivel_acesso = NivelAcesso(
            id=result['nivel_acesso_id'],
            nome=result['nivel_nome'],
            descricao=result['nivel_descricao'],
            nivel_hierarquia=result['nivel_hierarquia']
        )
        
        usuario = Usuario(
            id=result['id'],
            username=result['username'],
            password_hash=result['password_hash'],
            nome_completo=result['nome_completo'],
            email=result['email'],
            nivel_acesso_id=result['nivel_acesso_id'],
            ativo=bool(result['ativo']),
            ultimo_login=result['ultimo_login'],
            created_at=result['created_at'],
            updated_at=result['updated_at'],
            nivel_acesso=nivel_acesso
        )
        
        return usuario
    
    def _update_last_login(self, user_id: int):
        """Atualiza o timestamp do último login"""
        query = "UPDATE usuarios SET ultimo_login = ? WHERE id = ?"
        db_manager.execute_command(query, (datetime.now(), user_id))
    
    def get_user_by_id(self, user_id: int) -> Optional[Usuario]:
        """Busca usuário por ID"""
        query = """
            SELECT u.*, na.nome as nivel_nome, na.descricao as nivel_descricao,
                   na.nivel_hierarquia
            FROM usuarios u 
            JOIN niveis_acesso na ON u.nivel_acesso_id = na.id 
            WHERE u.id = ?
        """
        
        result = db_manager.execute_single(query, (user_id,))
        
        if not result:
            return None
        
        nivel_acesso = NivelAcesso(
            id=result['nivel_acesso_id'],
            nome=result['nivel_nome'],
            descricao=result['nivel_descricao'],
            nivel_hierarquia=result['nivel_hierarquia']
        )
        
        return Usuario(
            id=result['id'],
            username=result['username'],
            password_hash=result['password_hash'],
            nome_completo=result['nome_completo'],
            email=result['email'],
            nivel_acesso_id=result['nivel_acesso_id'],
            ativo=bool(result['ativo']),
            ultimo_login=result['ultimo_login'],
            created_at=result['created_at'],
            updated_at=result['updated_at'],
            nivel_acesso=nivel_acesso
        )
    
    def create_user(self, username: str, password: str, nome_completo: str, 
                   email: str, nivel_acesso_id: int) -> Optional[Usuario]:
        """Cria um novo usuário"""
        # Verifica se o username já existe
        existing = db_manager.execute_single(
            "SELECT id FROM usuarios WHERE username = ?", (username,)
        )
        
        if existing:
            raise ValueError("Nome de usuário já existe")
        
        # Hash da senha
        password_hash = security.hash_password(password)
        
        # Insere usuário
        query = """
            INSERT INTO usuarios (username, password_hash, nome_completo, email, nivel_acesso_id)
            VALUES (?, ?, ?, ?, ?)
        """
        
        user_id = db_manager.execute_command_return_id(
            query, (username, password_hash, nome_completo, email, nivel_acesso_id)
        )
        
        return self.get_user_by_id(user_id)
    
    def get_all_users(self):
        """Retorna todos os usuários"""
        query = """
            SELECT u.*, na.nome as nivel_nome 
            FROM usuarios u 
            JOIN niveis_acesso na ON u.nivel_acesso_id = na.id 
            ORDER BY u.nome_completo
        """
        return db_manager.execute_query(query)
    
    def get_niveis_acesso(self):
        """Retorna todos os níveis de acesso"""
        query = "SELECT * FROM niveis_acesso ORDER BY nivel_hierarquia"
        return db_manager.execute_query(query)
    
    def update_user(self, user_id: int, username: str, nome_completo: str, 
                   email: str, nivel_acesso_id: int, ativo: bool = True) -> bool:
        """Atualiza dados de um usuário (sem alterar senha)"""
        try:
            query = """
                UPDATE usuarios 
                SET username = ?, nome_completo = ?, email = ?, 
                    nivel_acesso_id = ?, ativo = ?, updated_at = ?
                WHERE id = ?
            """
            
            db_manager.execute_command(
                query, 
                (username, nome_completo, email, nivel_acesso_id, 
                 ativo, datetime.now(), user_id)
            )
            return True
        except Exception:
            return False
    
    def update_user_with_password(self, user_id: int, username: str, 
                                 nome_completo: str, email: str, 
                                 nivel_acesso_id: int, password: str, 
                                 ativo: bool = True) -> bool:
        """Atualiza dados de um usuário incluindo nova senha"""
        try:
            password_hash = security.hash_password(password)
            
            query = """
                UPDATE usuarios 
                SET username = ?, password_hash = ?, nome_completo = ?, email = ?, 
                    nivel_acesso_id = ?, ativo = ?, updated_at = ?
                WHERE id = ?
            """
            
            db_manager.execute_command(
                query, 
                (username, password_hash, nome_completo, email, 
                 nivel_acesso_id, ativo, datetime.now(), user_id)
            )
            return True
        except Exception:
            return False
    
    def delete_user(self, user_id: int) -> bool:
        """Exclui um usuário do sistema"""
        try:
            query = "DELETE FROM usuarios WHERE id = ?"
            db_manager.execute_command(query, (user_id,))
            return True
        except Exception:
            return False


# Instância singleton
auth_service = AuthService()
