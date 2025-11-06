#!/usr/bin/env python3
"""
Script para adicionar dados de exemplo ao sistema Wayne Industries
"""
import sys
import os

# Adiciona o diretório pai ao path para imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database.connection import db_manager


def add_sample_resources():
    """Adiciona recursos de exemplo"""
    
    # Recursos de exemplo para diferentes categorias
    sample_resources = [
        # Categoria: Equipamentos de Segurança (ID = 1)
        {
            'nome': 'Câmera de Segurança - Setor A1',
            'descricao': 'Câmera de alta resolução com visão noturna instalada no corredor principal',
            'categoria_id': 1,
            'codigo_identificacao': 'CAM-A1-001',
            'localizacao': 'Wayne Tower - Andar 1 - Corredor Principal',
            'status': 'ativo',
            'created_by': 1
        },
        {
            'nome': 'Sistema de Alarme - Laboratório',
            'descricao': 'Sistema integrado de detecção de movimento e intrusão',
            'categoria_id': 1,
            'codigo_identificacao': 'ALM-LAB-001',
            'localizacao': 'Wayne Enterprises - Laboratório de P&D',
            'status': 'ativo',
            'created_by': 1
        },
        {
            'nome': 'Sensor Biométrico - Entrada Principal',
            'descricao': 'Scanner de impressão digital e reconhecimento facial',
            'categoria_id': 1,
            'codigo_identificacao': 'BIO-ENT-001',
            'localizacao': 'Wayne Tower - Entrada Principal',
            'status': 'manutencao',
            'created_by': 1
        },
        
        # Categoria: Controle de Acesso (ID = 2)  
        {
            'nome': 'Terminal de Acesso - Elevador Executivo',
            'descricao': 'Terminal com leitor de cartão e teclado numérico',
            'categoria_id': 2,
            'codigo_identificacao': 'TER-ELV-001',
            'localizacao': 'Wayne Tower - Hall dos Elevadores',
            'status': 'ativo',
            'created_by': 1
        },
        {
            'nome': 'Fechadura Eletrônica - Cofre Principal',
            'descricao': 'Sistema de fechadura com múltiplos fatores de autenticação',
            'categoria_id': 2,
            'codigo_identificacao': 'FEC-COF-001',
            'localizacao': 'Wayne Tower - Subsolo - Cofre',
            'status': 'ativo',
            'created_by': 1
        },
        
        # Categoria: Proteção Física (ID = 3)
        {
            'nome': 'Barreira de Segurança - Perímetro Norte',
            'descricao': 'Cerca eletrificada com sensores de movimento',
            'categoria_id': 3,
            'codigo_identificacao': 'BAR-PER-N01',
            'localizacao': 'Wayne Manor - Perímetro Norte',
            'status': 'ativo',
            'created_by': 1
        },
        {
            'nome': 'Posto de Guarda - Portão Principal',
            'descricao': 'Cabine blindada com sistema de comunicação integrado',
            'categoria_id': 3,
            'codigo_identificacao': 'POS-POR-001',
            'localizacao': 'Wayne Enterprises - Portão Principal',
            'status': 'ativo',
            'created_by': 1
        },
        {
            'nome': 'Sistema Anti-Intrusão - Hangar',
            'descricao': 'Rede de sensores laser e detectores de movimento',
            'categoria_id': 3,
            'codigo_identificacao': 'ANT-HAN-001',
            'localizacao': 'Wayne Enterprises - Hangar Subterrâneo',
            'status': 'inativo',
            'created_by': 1
        },
        
        # Categoria: Monitoramento (ID = 4)
        {
            'nome': 'Central de Monitoramento - Sala de Controle',
            'descricao': 'Sistema central com múltiplos monitores e gravação 24/7',
            'categoria_id': 4,
            'codigo_identificacao': 'MON-CEN-001',
            'localizacao': 'Wayne Tower - Andar 15 - Sala de Segurança',
            'status': 'ativo',
            'created_by': 1
        },
        {
            'nome': 'Drone de Vigilância - Patrulha Externa',
            'descricao': 'Drone autônomo para patrulhamento do perímetro',
            'categoria_id': 4,
            'codigo_identificacao': 'DRO-PAT-001',
            'localizacao': 'Wayne Manor - Base de Drones',
            'status': 'manutencao',
            'created_by': 1
        }
    ]
    
    try:
        # Insere recursos de exemplo
        for resource in sample_resources:
            query = """
                INSERT INTO recursos 
                (nome, descricao, categoria_id, codigo_identificacao, localizacao, status, created_by)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """
            
            db_manager.execute_command(query, (
                resource['nome'],
                resource['descricao'], 
                resource['categoria_id'],
                resource['codigo_identificacao'],
                resource['localizacao'],
                resource['status'],
                resource['created_by']
            ))
        
        print(f"✓ {len(sample_resources)} recursos de exemplo adicionados com sucesso!")
        
        # Mostra estatísticas
        stats_query = """
            SELECT 
                status,
                COUNT(*) as total
            FROM recursos 
            GROUP BY status
        """
        stats = db_manager.execute_query(stats_query)
        
        print("\n📊 Estatísticas dos recursos:")
        for stat in stats:
            print(f"  - {stat['status'].title()}: {stat['total']} recursos")
        
    except Exception as e:
        print(f"❌ Erro ao adicionar recursos: {e}")
        return False
    
    return True


def main():
    """Função principal"""
    print("🏢 Adicionando dados de exemplo ao Sistema Wayne Industries...")
    print("=" * 60)
    
    if add_sample_resources():
        print("\n✅ Dados de exemplo adicionados com sucesso!")
        print("\nVocê pode agora testar o sistema com recursos realistas.")
        print("\n🔐 Use as credenciais:")
        print("   Admin: admin / admin123")
        print("   Gerente: gerente1 / gerente123") 
        print("   Funcionário: func1 / func123")
    else:
        print("\n❌ Falha ao adicionar dados de exemplo.")
        sys.exit(1)


if __name__ == "__main__":
    main()
