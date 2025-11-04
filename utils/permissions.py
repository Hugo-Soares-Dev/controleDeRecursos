"""
Sistema de controle de permissões baseado em roles
"""
from enum import Enum
from typing import List, Dict, Any


class Permission(Enum):
    """Enumeração de permissões do sistema"""
    # Permissões de visualização
    VIEW_DASHBOARD = "view_dashboard"
    VIEW_RESOURCES = "view_resources"
    VIEW_USERS = "view_users"
    VIEW_LOGS = "view_logs"
    
    # Permissões de gestão de recursos
    CREATE_RESOURCE = "create_resource"
    EDIT_RESOURCE = "edit_resource"
    DELETE_RESOURCE = "delete_resource"
    
    # Permissões de gestão de usuários
    CREATE_USER = "create_user"
    EDIT_USER = "edit_user"
    DELETE_USER = "delete_user"
    MANAGE_PERMISSIONS = "manage_permissions"
    
    # Permissões administrativas
    SYSTEM_CONFIG = "system_config"
    VIEW_AUDIT_LOGS = "view_audit_logs"


class Role(Enum):
    """Enumeração de roles do sistema"""
    FUNCIONARIO = "funcionario"
    GERENTE = "gerente"
    ADMIN_SEGURANCA = "admin_seguranca"


class PermissionManager:
    """Gerenciador de permissões do sistema"""
    
    # Mapa de permissões por role
    ROLE_PERMISSIONS: Dict[Role, List[Permission]] = {
        Role.FUNCIONARIO: [
            Permission.VIEW_DASHBOARD,
        ],
        
        Role.GERENTE: [
            Permission.VIEW_DASHBOARD,
            Permission.VIEW_RESOURCES,
            Permission.CREATE_RESOURCE,
            Permission.EDIT_RESOURCE,
            Permission.DELETE_RESOURCE,
        ],
        
        Role.ADMIN_SEGURANCA: [
            # Todas as permissões
            Permission.VIEW_DASHBOARD,
            Permission.VIEW_RESOURCES,
            Permission.VIEW_USERS,
            Permission.VIEW_LOGS,
            Permission.CREATE_RESOURCE,
            Permission.EDIT_RESOURCE,
            Permission.DELETE_RESOURCE,
            Permission.CREATE_USER,
            Permission.EDIT_USER,
            Permission.DELETE_USER,
            Permission.MANAGE_PERMISSIONS,
            Permission.SYSTEM_CONFIG,
            Permission.VIEW_AUDIT_LOGS,
        ]
    }
    
    @classmethod
    def has_permission(cls, user_role: str, permission: Permission) -> bool:
        """Verifica se um role tem uma permissão específica"""
        try:
            role_enum = Role(user_role)
            return permission in cls.ROLE_PERMISSIONS.get(role_enum, [])
        except ValueError:
            return False
    
    @classmethod
    def get_role_permissions(cls, user_role: str) -> List[Permission]:
        """Retorna todas as permissões de um role"""
        try:
            role_enum = Role(user_role)
            return cls.ROLE_PERMISSIONS.get(role_enum, [])
        except ValueError:
            return []
    
    @classmethod
    def can_access_resource_management(cls, user_role: str) -> bool:
        """Verifica se o usuário pode acessar o gerenciamento de recursos"""
        return cls.has_permission(user_role, Permission.VIEW_RESOURCES)
    
    @classmethod
    def can_manage_users(cls, user_role: str) -> bool:
        """Verifica se o usuário pode gerenciar outros usuários"""
        return cls.has_permission(user_role, Permission.VIEW_USERS)
    
    @classmethod
    def can_view_admin_features(cls, user_role: str) -> bool:
        """Verifica se o usuário pode ver funcionalidades administrativas"""
        return cls.has_permission(user_role, Permission.SYSTEM_CONFIG)


# Instância global
permissions = PermissionManager()
