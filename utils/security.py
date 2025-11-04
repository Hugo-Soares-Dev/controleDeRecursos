"""
Utilitários de segurança para hashing de senhas
"""
import bcrypt
import hashlib


class SecurityUtils:
    """Utilitários para operações de segurança"""
    
    @staticmethod
    def hash_password(password: str) -> str:
        """Gera hash da senha usando bcrypt"""
        salt = bcrypt.gensalt()
        hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
        return hashed.decode('utf-8')
    
    @staticmethod
    def verify_password(password: str, hashed: str) -> bool:
        """Verifica se a senha confere com o hash"""
        try:
            return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))
        except Exception:
            return False
    
    @staticmethod
    def generate_session_token(user_id: int, username: str) -> str:
        """Gera token de sessão simples"""
        import time
        data = f"{user_id}:{username}:{time.time()}"
        return hashlib.sha256(data.encode()).hexdigest()


# Instância global
security = SecurityUtils()
