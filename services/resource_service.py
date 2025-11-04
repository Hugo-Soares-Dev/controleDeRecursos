"""
Serviços de gestão de recursos
"""
from typing import List, Optional
from database.connection import db_manager
from database.models import Recurso, CategoriaRecurso


class ResourceService:
    """Serviço de gestão de recursos"""
    
    def get_all_resources(self) -> List[dict]:
        """Retorna todos os recursos com suas categorias"""
        query = """
            SELECT r.*, c.nome as categoria_nome, c.icone as categoria_icone
            FROM recursos r
            JOIN categorias_recursos c ON r.categoria_id = c.id
            ORDER BY r.nome
        """
        return db_manager.execute_query(query)
    
    def get_resources_by_category(self, categoria_id: int) -> List[dict]:
        """Retorna recursos de uma categoria específica"""
        query = """
            SELECT r.*, c.nome as categoria_nome, c.icone as categoria_icone
            FROM recursos r
            JOIN categorias_recursos c ON r.categoria_id = c.id
            WHERE r.categoria_id = ?
            ORDER BY r.nome
        """
        return db_manager.execute_query(query, (categoria_id,))
    
    def get_resource_by_id(self, resource_id: int) -> Optional[dict]:
        """Busca um recurso por ID"""
        query = """
            SELECT r.*, c.nome as categoria_nome, c.icone as categoria_icone
            FROM recursos r
            JOIN categorias_recursos c ON r.categoria_id = c.id
            WHERE r.id = ?
        """
        return db_manager.execute_single(query, (resource_id,))
    
    def create_resource(self, nome: str, descricao: str, categoria_id: int,
                       codigo_identificacao: str, localizacao: str, 
                       status: str = 'ativo', created_by: int = None) -> int:
        """Cria um novo recurso"""
        query = """
            INSERT INTO recursos 
            (nome, descricao, categoria_id, codigo_identificacao, localizacao, status, created_by)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """
        
        return db_manager.execute_command_return_id(
            query, (nome, descricao, categoria_id, codigo_identificacao, 
                   localizacao, status, created_by)
        )
    
    def update_resource(self, resource_id: int, nome: str, descricao: str, 
                       categoria_id: int, codigo_identificacao: str, 
                       localizacao: str, status: str) -> bool:
        """Atualiza um recurso existente"""
        query = """
            UPDATE recursos 
            SET nome = ?, descricao = ?, categoria_id = ?, 
                codigo_identificacao = ?, localizacao = ?, status = ?,
                updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
        """
        
        rows_affected = db_manager.execute_command(
            query, (nome, descricao, categoria_id, codigo_identificacao, 
                   localizacao, status, resource_id)
        )
        
        return rows_affected > 0
    
    def delete_resource(self, resource_id: int) -> bool:
        """Remove um recurso"""
        query = "DELETE FROM recursos WHERE id = ?"
        rows_affected = db_manager.execute_command(query, (resource_id,))
        return rows_affected > 0
    
    def get_all_categories(self) -> List[dict]:
        """Retorna todas as categorias de recursos"""
        query = "SELECT * FROM categorias_recursos ORDER BY nome"
        return db_manager.execute_query(query)
    
    def get_resources_count_by_status(self) -> dict:
        """Retorna contagem de recursos por status"""
        query = """
            SELECT status, COUNT(*) as quantidade 
            FROM recursos 
            GROUP BY status
        """
        results = db_manager.execute_query(query)
        return {row['status']: row['quantidade'] for row in results}
    
    def get_resources_count_by_category(self) -> dict:
        """Retorna contagem de recursos por categoria"""
        query = """
            SELECT c.nome, COUNT(r.id) as quantidade
            FROM categorias_recursos c
            LEFT JOIN recursos r ON c.id = r.categoria_id
            GROUP BY c.id, c.nome
            ORDER BY c.nome
        """
        results = db_manager.execute_query(query)
        return {row['nome']: row['quantidade'] for row in results}
    
    def search_resources(self, search_term: str) -> List[dict]:
        """Busca recursos por termo de pesquisa"""
        query = """
            SELECT r.*, c.nome as categoria_nome, c.icone as categoria_icone
            FROM recursos r
            JOIN categorias_recursos c ON r.categoria_id = c.id
            WHERE r.nome LIKE ? OR r.descricao LIKE ? OR r.codigo_identificacao LIKE ?
            ORDER BY r.nome
        """
        search_pattern = f"%{search_term}%"
        return db_manager.execute_query(query, (search_pattern, search_pattern, search_pattern))


# Instância singleton
resource_service = ResourceService()
