"""
Tela Principal (Dashboard) do Sistema de Segurança Wayne Industries
"""
import customtkinter as ctk
from tkinter import ttk
from config import APP_NAME, COLORS
from gui.components import WayneButton, WayneLabel, WayneFrame, StatusBar, ConfirmDialog
from utils.permissions import permissions, Permission
from services.resource_service import resource_service
from services.auth_service import auth_service


class MainWindow:
    """Janela principal da aplicação (Dashboard)"""
    
    def __init__(self, user):
        self.user = user
        
        # Configuração da janela
        self.window = ctk.CTk()
        self.window.title(f"{APP_NAME} - Dashboard")
        self.window.geometry("1200x800")
        self.window.minsize(800, 600)
        
        # Centralizar janela
        self.center_window()
        
        # Criar interface
        self.create_widgets()
        
        # Carregar dados iniciais
        self.load_dashboard_data()
        
        # Configurar eventos
        self.setup_events()
    
    def center_window(self):
        """Centraliza a janela na tela"""
        self.window.update_idletasks()
        width = 1200
        height = 800
        x = (self.window.winfo_screenwidth() // 2) - (width // 2)
        y = (self.window.winfo_screenheight() // 2) - (height // 2)
        self.window.geometry(f"{width}x{height}+{x}+{y}")
    
    def create_widgets(self):
        """Cria os widgets da interface"""
        
        # Header Frame
        self.header_frame = ctk.CTkFrame(
            self.window, 
            height=80, 
            fg_color=COLORS['primary']
        )
        self.header_frame.pack(fill='x', padx=10, pady=(10, 0))
        self.header_frame.pack_propagate(False)
        
        # Título no header
        self.title_label = ctk.CTkLabel(
            self.header_frame,
            text="WAYNE INDUSTRIES - DASHBOARD DE SEGURANÇA",
            font=('Arial', 20, 'bold'),
            text_color=COLORS['accent']
        )
        self.title_label.pack(side='left', padx=20, pady=20)
        
        # Botões do header (baseados em permissões)
        self.create_header_buttons()
        
        # Frame principal
        self.main_frame = ctk.CTkFrame(self.window)
        self.main_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Criar seções do dashboard
        self.create_stats_section()
        self.create_resources_section()
        
        # Status bar
        self.status_bar = StatusBar(self.window)
        self.status_bar.pack(fill='x', side='bottom')
        self.status_bar.set_user(self.user.nome_completo, self.user.nivel_acesso.nome.title())
    
    def create_header_buttons(self):
        """Cria botões do header baseados nas permissões do usuário"""
        button_frame = ctk.CTkFrame(self.header_frame, fg_color='transparent')
        button_frame.pack(side='right', padx=20, pady=15)
        
        # Botão Gerenciar Recursos (apenas gerentes e admins)
        if permissions.can_access_resource_management(self.user.nivel_acesso.nome):
            self.resources_button = WayneButton(
                button_frame,
                text="Gerenciar Recursos",
                command=self.open_resources_window,
                width=150
            )
            self.resources_button.pack(side='left', padx=5)
        
        # Botão Gerenciar Usuários (apenas admins)
        if permissions.can_manage_users(self.user.nivel_acesso.nome):
            self.users_button = WayneButton(
                button_frame,
                text="Gerenciar Usuários",
                command=self.open_users_window,
                width=150
            )
            self.users_button.pack(side='left', padx=5)
        
        # Botão Logout
        self.logout_button = WayneButton(
            button_frame,
            text="Sair",
            command=self.logout,
            fg_color=COLORS['danger'],
            hover_color='#a02622',
            width=100
        )
        self.logout_button.pack(side='left', padx=5)
    
    def create_stats_section(self):
        """Cria a seção de estatísticas"""
        stats_frame = WayneFrame(self.main_frame)
        stats_frame.pack(fill='x', padx=20, pady=20)
        
        # Título da seção
        stats_title = WayneLabel(
            stats_frame,
            text="ESTATÍSTICAS DO SISTEMA",
            font=('Arial', 16, 'bold')
        )
        stats_title.pack(pady=(15, 10))
        
        # Frame para os cards de estatísticas
        self.cards_frame = ctk.CTkFrame(stats_frame, fg_color='transparent')
        self.cards_frame.pack(fill='x', padx=20, pady=10)
        
        # Cards de estatísticas (serão preenchidos dinamicamente)
        self.stats_cards = {}
    
    def create_resources_section(self):
        """Cria a seção de recursos recentes"""
        resources_frame = WayneFrame(self.main_frame)
        resources_frame.pack(fill='both', expand=True, padx=20, pady=(0, 20))
        
        # Título da seção
        resources_title = WayneLabel(
            resources_frame,
            text="RECURSOS RECENTES",
            font=('Arial', 16, 'bold')
        )
        resources_title.pack(pady=(15, 10))
        
        # Frame para a tabela
        table_frame = ctk.CTkFrame(resources_frame)
        table_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Criar Treeview para mostrar recursos
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('Treeview', 
                       background=COLORS['light'],
                       foreground=COLORS['dark'],
                       rowheight=25,
                       fieldbackground=COLORS['light'])
        style.configure('Treeview.Heading',
                       background=COLORS['primary'],
                       foreground=COLORS['accent'],
                       font=('Arial', 10, 'bold'))
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(table_frame)
        scrollbar.pack(side='right', fill='y')
        
        # Treeview
        self.resources_tree = ttk.Treeview(
            table_frame,
            columns=('Nome', 'Categoria', 'Localização', 'Status'),
            show='headings',
            yscrollcommand=scrollbar.set
        )
        
        # Configurar colunas
        self.resources_tree.heading('Nome', text='Nome')
        self.resources_tree.heading('Categoria', text='Categoria')
        self.resources_tree.heading('Localização', text='Localização')
        self.resources_tree.heading('Status', text='Status')
        
        self.resources_tree.column('Nome', width=300)
        self.resources_tree.column('Categoria', width=150)
        self.resources_tree.column('Localização', width=200)
        self.resources_tree.column('Status', width=100)
        
        self.resources_tree.pack(fill='both', expand=True)
        scrollbar.config(command=self.resources_tree.yview)
    
    def create_stat_card(self, parent, title: str, value: str, color: str):
        """Cria um card de estatística"""
        card = ctk.CTkFrame(
            parent,
            width=200,
            height=100,
            fg_color=color,
            corner_radius=10
        )
        card.pack(side='left', padx=10, pady=5)
        card.pack_propagate(False)
        
        # Valor
        value_label = ctk.CTkLabel(
            card,
            text=value,
            font=('Arial', 24, 'bold'),
            text_color='white'
        )
        value_label.pack(pady=(15, 5))
        
        # Título
        title_label = ctk.CTkLabel(
            card,
            text=title,
            font=('Arial', 12),
            text_color='white'
        )
        title_label.pack()
        
        return card
    
    def load_dashboard_data(self):
        """Carrega dados para o dashboard"""
        try:
            # Carrega estatísticas de recursos
            resources_by_status = resource_service.get_resources_count_by_status()
            resources_by_category = resource_service.get_resources_count_by_category()
            
            # Limpa cards existentes
            for widget in self.cards_frame.winfo_children():
                widget.destroy()
            
            # Total de recursos
            total_resources = sum(resources_by_status.values())
            self.create_stat_card(
                self.cards_frame,
                "Total de Recursos",
                str(total_resources),
                COLORS['info']
            )
            
            # Recursos ativos
            active_resources = resources_by_status.get('ativo', 0)
            self.create_stat_card(
                self.cards_frame,
                "Recursos Ativos",
                str(active_resources),
                COLORS['success']
            )
            
            # Recursos em manutenção
            maintenance_resources = resources_by_status.get('manutencao', 0)
            self.create_stat_card(
                self.cards_frame,
                "Em Manutenção",
                str(maintenance_resources),
                COLORS['warning']
            )
            
            # Recursos inativos
            inactive_resources = resources_by_status.get('inativo', 0)
            self.create_stat_card(
                self.cards_frame,
                "Recursos Inativos",
                str(inactive_resources),
                COLORS['danger']
            )
            
            # Carrega lista de recursos recentes
            self.load_resources_list()
            
            self.status_bar.set_status("Dados atualizados")
            
        except Exception as e:
            self.status_bar.set_status(f"Erro ao carregar dados: {str(e)}")
    
    def load_resources_list(self):
        """Carrega a lista de recursos na tabela"""
        # Limpa tabela
        for item in self.resources_tree.get_children():
            self.resources_tree.delete(item)
        
        try:
            # Busca recursos
            resources = resource_service.get_all_resources()
            
            # Adiciona na tabela (últimos 50 recursos)
            for resource in resources[:50]:
                status_text = resource['status'].title()
                self.resources_tree.insert('', 'end', values=(
                    resource['nome'],
                    resource['categoria_nome'],
                    resource['localizacao'] or 'N/A',
                    status_text
                ))
                
        except Exception as e:
            self.status_bar.set_status(f"Erro ao carregar recursos: {str(e)}")
    
    def open_resources_window(self):
        """Abre a janela de gerenciamento de recursos"""
        from gui.resources_window import ResourcesWindow
        resources_window = ResourcesWindow(self.user)
        resources_window.run()
        # Recarrega dados após fechar a janela
        self.load_dashboard_data()
    
    def open_users_window(self):
        """Abre a janela de gerenciamento de usuários"""
        # TODO: Implementar janela de usuários
        self.status_bar.set_status("Funcionalidade em desenvolvimento")
    
    def logout(self):
        """Executa logout"""
        dialog = ConfirmDialog(
            self.window,
            "Confirmar Logout",
            "Tem certeza que deseja sair do sistema?"
        )
        dialog.wait_window()
        
        if dialog.result:
            self.window.quit()
    
    def setup_events(self):
        """Configura eventos da interface"""
        # Fechar janela
        self.window.protocol("WM_DELETE_WINDOW", self.logout)
        
        # Atualizar dados periodicamente (a cada 30 segundos)
        self.window.after(30000, self.auto_refresh)
    
    def auto_refresh(self):
        """Atualiza dados automaticamente"""
        self.load_dashboard_data()
        # Agenda próxima atualização
        self.window.after(30000, self.auto_refresh)
    
    def run(self):
        """Executa a janela principal"""
        self.window.mainloop()


if __name__ == "__main__":
    # Teste da tela principal
    from database.models import Usuario, NivelAcesso
    
    # Usuário de teste
    nivel = NivelAcesso(1, "admin_seguranca", "Admin", 3)
    user = Usuario(1, "admin", "", "Administrador", "admin@wayne.com", 1, nivel_acesso=nivel)
    
    main_window = MainWindow(user)
    main_window.run()
