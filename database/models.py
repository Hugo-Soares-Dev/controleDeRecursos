"""
Modelos de dados para o sistema
"""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class NivelAcesso:
    """Modelo para níveis de acesso"""
    id: Optional[int]
    nome: str
    descricao: str
    nivel_hierarquia: int
    created_at: Optional[datetime] = None


@dataclass
class Usuario:
    """Modelo para usuários"""
    id: Optional[int]
    username: str
    password_hash: str
    nome_completo: str
    email: Optional[str]
    nivel_acesso_id: int
    ativo: bool = True
    ultimo_login: Optional[datetime] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    
    # Propriedades calculadas
    nivel_acesso: Optional[NivelAcesso] = None


@dataclass
class CategoriaRecurso:
    """Modelo para categorias de recursos"""
    id: Optional[int]
    nome: str
    descricao: str
    icone: Optional[str]
    created_at: Optional[datetime] = None


@dataclass
class Recurso:
    """Modelo para recursos"""
    id: Optional[int]
    nome: str
    descricao: str
    categoria_id: int
    codigo_identificacao: Optional[str]
    localizacao: Optional[str]
    status: str = 'ativo'
    data_aquisicao: Optional[datetime] = None
    valor_aquisicao: Optional[float] = None
    observacoes: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    created_by: Optional[int] = None
    
    # Propriedades calculadas
    categoria: Optional[CategoriaRecurso] = None


@dataclass
class LogAtividade:
    """Modelo para log de atividades"""
    id: Optional[int]
    usuario_id: int
    acao: str
    tabela_afetada: Optional[str]
    registro_id: Optional[int]
    detalhes: Optional[str]
    ip_address: Optional[str]
    timestamp: Optional[datetime] = None
