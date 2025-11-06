"""
Tela de Gerenciamento de Recursos do Sistema Wayne Industries
"""
import customtkinter as ctk
from tkinter import ttk
from config import COLORS
from gui.components import WayneButton, WayneEntry, WayneLabel, WayneFrame, ConfirmDialog, show_error_dialog, show_info_dialog
from services.resource_service import resource_service


class ResourcesWindow:
    """Janela de gerenciamento de recursos"""
    
    def __init__(self, user):
        self.user = user
        self.selected_resource = None
        
        # Janela
        self.window = ctk.CTkToplevel()
        self.window.title("Gerenciar Recursos - Wayne Industries")
        self.window.geometry("1000x700")
        self.window.resizable(True, True)
        
        # Centralizar
        self.center_window()
        
        # Criar interface
        self.create_widgets()
        
        # Carregar dados
        self.load_resources()
        self.load_categories()
    
    def center_window(self):
        """Centraliza a janela"""
        self.window.update_idletasks()
        width = 1000
        height = 700
        x = (self.window.winfo_screenwidth() // 2) - (width // 2)
        y = (self.window.winfo_screenheight() // 2) - (height // 2)
        self.window.geometry(f"{width}x{height}+{x}+{y}")
    
    def create_widgets(self):
        """Cria widgets da interface"""
        
        # Header
        header_frame = ctk.CTkFrame(self.window, height=60, fg_color=COLORS['primary'])
        header_frame.pack(fill='x', padx=10, pady=(10, 0))
        header_frame.pack_propagate(False)
        
        title_label = ctk.CTkLabel(
            header_frame,
            text="GERENCIAMENTO DE RECURSOS",
            font=('Arial', 18, 'bold'),
            text_color=COLORS['accent']
        )
        title_label.pack(pady=15)
        
        # Frame principal
        main_frame = ctk.CTkFrame(self.window)
        main_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Frame esquerdo - Lista de recursos
        self.create_resources_list(main_frame)
        
        # Frame direito - Formulário
        self.create_resource_form(main_frame)
    
    def create_resources_list(self, parent):
        """Cria a lista de recursos"""
        list_frame = WayneFrame(parent)
        list_frame.pack(side='left', fill='both', expand=True, padx=(10, 5), pady=10)
        
        # Título e controles
        controls_frame = ctk.CTkFrame(list_frame, fg_color='transparent')
        controls_frame.pack(fill='x', padx=10, pady=10)
        
        WayneLabel(controls_frame, text="RECURSOS", font=('Arial', 14, 'bold')).pack(side='left')
        
        # Botão atualizar
        WayneButton(
            controls_frame,
            text="Atualizar",
            command=self.load_resources,
            width=100,
            height=30
        ).pack(side='right', padx=5)
        
        # Campo de busca e filtros
        search_frame = ctk.CTkFrame(list_frame, fg_color='transparent')
        search_frame.pack(fill='x', padx=10, pady=5)
        
        WayneLabel(search_frame, text="Buscar:").pack(side='left', padx=(0, 5))
        
        self.search_entry = WayneEntry(search_frame, placeholder_text="Digite para buscar...")
        self.search_entry.pack(side='left', fill='x', expand=True, padx=(0, 10))
        self.search_entry.bind('<KeyRelease>', self.on_search)
        
        # Filtro por status
        WayneLabel(search_frame, text="Status:").pack(side='left', padx=(10, 5))
        self.status_filter = ctk.CTkComboBox(
            search_frame,
            values=['Todos', 'Ativo', 'Manutenção', 'Inativo'],
            width=120,
            command=self.on_filter_change
        )
        self.status_filter.pack(side='left', padx=(0, 5))
        self.status_filter.set('Todos')
        
        # Tabela de recursos
        table_frame = ctk.CTkFrame(list_frame)
        table_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(table_frame)
        scrollbar.pack(side='right', fill='y')
        
        # Treeview
        self.resources_tree = ttk.Treeview(
            table_frame,
            columns=('ID', 'Nome', 'Categoria', 'Status', 'Localização'),
            show='headings',
            yscrollcommand=scrollbar.set
        )
        
        # Configurar colunas
        self.resources_tree.heading('ID', text='ID')
        self.resources_tree.heading('Nome', text='Nome')
        self.resources_tree.heading('Categoria', text='Categoria')
        self.resources_tree.heading('Status', text='Status')
        self.resources_tree.heading('Localização', text='Localização')
        
        self.resources_tree.column('ID', width=50)
        self.resources_tree.column('Nome', width=200)
        self.resources_tree.column('Categoria', width=120)
        self.resources_tree.column('Status', width=80)
        self.resources_tree.column('Localização', width=150)
        
        self.resources_tree.pack(fill='both', expand=True)
        scrollbar.config(command=self.resources_tree.yview)
        
        # Bind eventos
        self.resources_tree.bind('<<TreeviewSelect>>', self.on_resource_select)
        self.resources_tree.bind('<Double-1>', self.on_resource_double_click)
    
    def create_resource_form(self, parent):
        """Cria o formulário de recursos"""
        form_frame = WayneFrame(parent)
        form_frame.pack(side='right', fill='y', padx=(5, 10), pady=10)
        form_frame.configure(width=350)
        form_frame.pack_propagate(False)
        
        # Título
        title_label = WayneLabel(
            form_frame,
            text="DETALHES DO RECURSO",
            font=('Arial', 14, 'bold')
        )
        title_label.pack(pady=(15, 20))
        
        # Formulário
        form_content = ctk.CTkScrollableFrame(form_frame)
        form_content.pack(fill='both', expand=True, padx=15, pady=10)
        
        # Campo Nome
        WayneLabel(form_content, text="Nome:").pack(anchor='w', pady=(10, 5))
        self.name_entry = WayneEntry(form_content, width=300)
        self.name_entry.pack(pady=(0, 10))
        
        # Campo Descrição
        WayneLabel(form_content, text="Descrição:").pack(anchor='w', pady=(0, 5))
        self.description_entry = ctk.CTkTextbox(form_content, width=300, height=80)
        self.description_entry.pack(pady=(0, 10))
        
        # Campo Categoria
        WayneLabel(form_content, text="Categoria:").pack(anchor='w', pady=(0, 5))
        self.category_combo = ctk.CTkComboBox(form_content, width=300)
        self.category_combo.pack(pady=(0, 10))
        
        # Campo Código
        WayneLabel(form_content, text="Código de Identificação:").pack(anchor='w', pady=(0, 5))
        self.code_entry = WayneEntry(form_content, width=300)
        self.code_entry.pack(pady=(0, 10))
        
        # Campo Localização
        WayneLabel(form_content, text="Localização:").pack(anchor='w', pady=(0, 5))
        self.location_entry = WayneEntry(form_content, width=300)
        self.location_entry.pack(pady=(0, 10))
        
        # Campo Status
        WayneLabel(form_content, text="Status:").pack(anchor='w', pady=(0, 5))
        self.status_combo = ctk.CTkComboBox(
            form_content,
            values=['ativo', 'manutencao', 'inativo'],
            width=300
        )
        self.status_combo.pack(pady=(0, 20))
        
        # Botões
        buttons_frame = ctk.CTkFrame(form_content, fg_color='transparent')
        buttons_frame.pack(fill='x', pady=10)
        
        self.new_button = WayneButton(
            buttons_frame,
            text="Novo",
            command=self.new_resource,
            fg_color=COLORS['info'],
            width=140
        )
        self.new_button.pack(side='left', padx=(0, 5))
        
        self.save_button = WayneButton(
            buttons_frame,
            text="Salvar",
            command=self.save_resource,
            fg_color=COLORS['success'],
            width=140
        )
        self.save_button.pack(side='right', padx=(5, 0))
        
        # Segunda linha de botões
        buttons_frame2 = ctk.CTkFrame(form_content, fg_color='transparent')
        buttons_frame2.pack(fill='x', pady=(5, 10))
        
        self.edit_button = WayneButton(
            buttons_frame2,
            text="Editar",
            command=self.edit_resource,
            fg_color=COLORS['warning'],
            width=140
        )
        self.edit_button.pack(side='left', padx=(0, 5))
        
        self.delete_button = WayneButton(
            buttons_frame2,
            text="Excluir",
            command=self.delete_resource,
            fg_color=COLORS['danger'],
            width=140
        )
        self.delete_button.pack(side='right', padx=(5, 0))
        
        # Inicialmente desabilita botões de edição
        self.set_form_state('new')
    
    def load_resources(self):
        """Carrega recursos na tabela"""
        # Reseta filtros
        self.search_entry.delete(0, 'end')
        self.status_filter.set('Todos')
        
        # Aplica filtros (que carregará todos os recursos)
        self.filter_resources()
    
    def load_categories(self):
        """Carrega categorias no combobox"""
        try:
            categories = resource_service.get_all_categories()
            category_names = [cat['nome'] for cat in categories]
            self.category_combo.configure(values=category_names)
            if category_names:
                self.category_combo.set(category_names[0])
        except Exception as e:
            show_error_dialog(self.window, "Erro", f"Erro ao carregar categorias: {str(e)}")
    
    def on_search(self, event):
        """Realiza busca de recursos"""
        self.filter_resources()
    
    def on_filter_change(self, value):
        """Callback para mudança de filtro"""
        self.filter_resources()
    
    def filter_resources(self):
        """Aplica filtros e busca aos recursos"""
        search_term = self.search_entry.get().lower()
        status_filter = self.status_filter.get()
        
        # Limpa tabela
        for item in self.resources_tree.get_children():
            self.resources_tree.delete(item)
        
        try:
            resources = resource_service.get_all_resources()
            
            for resource in resources:
                # Filtro por busca
                if search_term:
                    if not (search_term in resource['nome'].lower() or 
                           search_term in resource['categoria_nome'].lower() or
                           search_term in (resource['localizacao'] or '').lower() or
                           search_term in (resource['codigo_identificacao'] or '').lower()):
                        continue
                
                # Filtro por status
                if status_filter != 'Todos':
                    status_map = {
                        'Ativo': 'ativo',
                        'Manutenção': 'manutencao', 
                        'Inativo': 'inativo'
                    }
                    if resource['status'] != status_map.get(status_filter):
                        continue
                
                self.resources_tree.insert('', 'end', values=(
                    resource['id'],
                    resource['nome'],
                    resource['categoria_nome'],
                    resource['status'].title(),
                    resource['localizacao'] or 'N/A'
                ))
        except Exception as e:
            show_error_dialog(self.window, "Erro", f"Erro na busca: {str(e)}")
    
    def on_resource_select(self, event):
        """Evento de seleção de recurso"""
        selection = self.resources_tree.selection()
        if selection:
            item = self.resources_tree.item(selection[0])
            resource_id = item['values'][0]
            self.load_resource_details(resource_id)
    
    def on_resource_double_click(self, event):
        """Evento de duplo clique - edita recurso"""
        self.edit_resource()
    
    def load_resource_details(self, resource_id):
        """Carrega detalhes de um recurso no formulário"""
        try:
            resource = resource_service.get_resource_by_id(resource_id)
            if resource:
                self.selected_resource = resource
                
                # Preenche formulário
                self.name_entry.delete(0, 'end')
                self.name_entry.insert(0, resource['nome'])
                
                self.description_entry.delete('1.0', 'end')
                self.description_entry.insert('1.0', resource['descricao'] or '')
                
                self.category_combo.set(resource['categoria_nome'])
                
                self.code_entry.delete(0, 'end')
                self.code_entry.insert(0, resource['codigo_identificacao'] or '')
                
                self.location_entry.delete(0, 'end')
                self.location_entry.insert(0, resource['localizacao'] or '')
                
                self.status_combo.set(resource['status'])
                
                self.set_form_state('view')
        except Exception as e:
            show_error_dialog(self.window, "Erro", f"Erro ao carregar recurso: {str(e)}")
    
    def new_resource(self):
        """Prepara formulário para novo recurso"""
        self.clear_form()
        self.selected_resource = None
        self.set_form_state('edit')
    
    def edit_resource(self):
        """Habilita edição do recurso selecionado"""
        if self.selected_resource:
            self.set_form_state('edit')
        else:
            show_info_dialog(self.window, "Aviso", "Selecione um recurso para editar")
    
    def save_resource(self):
        """Salva recurso (novo ou editado)"""
        try:
            # Validações
            name = self.name_entry.get().strip()
            if not name:
                show_error_dialog(self.window, "Erro", "Nome é obrigatório")
                return
            
            description = self.description_entry.get('1.0', 'end').strip()
            category_name = self.category_combo.get()
            code = self.code_entry.get().strip()
            location = self.location_entry.get().strip()
            status = self.status_combo.get()
            
            # Busca ID da categoria
            categories = resource_service.get_all_categories()
            category_id = next((cat['id'] for cat in categories if cat['nome'] == category_name), None)
            
            if not category_id:
                show_error_dialog(self.window, "Erro", "Categoria inválida")
                return
            
            if self.selected_resource:
                # Atualizar recurso existente
                success = resource_service.update_resource(
                    self.selected_resource['id'],
                    name, description, category_id, code, location, status
                )
                if success:
                    message = "Recurso atualizado com sucesso!"
                else:
                    show_error_dialog(self.window, "Erro", "Falha ao atualizar recurso")
                    return
            else:
                # Criar novo recurso
                resource_id = resource_service.create_resource(
                    name, description, category_id, code, location, status, self.user.id
                )
                if resource_id:
                    success = True
                    message = "Recurso criado com sucesso!"
                else:
                    show_error_dialog(self.window, "Erro", "Falha ao criar recurso")
                    return
            
            show_info_dialog(self.window, "Sucesso", message)
            self.load_resources()
            self.clear_form()
            self.set_form_state('new')
                
        except Exception as e:
            show_error_dialog(self.window, "Erro", f"Erro ao salvar: {str(e)}")
    
    def delete_resource(self):
        """Exclui recurso selecionado"""
        if not self.selected_resource:
            show_info_dialog(self.window, "Aviso", "Selecione um recurso para excluir")
            return
        
        dialog = ConfirmDialog(
            self.window,
            "Confirmar Exclusão",
            f"Tem certeza que deseja excluir o recurso '{self.selected_resource['nome']}'?\n\nEsta ação não pode ser desfeita."
        )
        dialog.wait_window()
        
        if dialog.result:
            try:
                # Debug - print para verificar se chegou aqui
                print(f"Tentando excluir recurso ID: {self.selected_resource['id']}")
                
                success = resource_service.delete_resource(self.selected_resource['id'])
                
                print(f"Resultado da exclusão: {success}")
                
                if success:
                    show_info_dialog(self.window, "Sucesso", "Recurso excluído com sucesso!")
                    self.selected_resource = None  # Limpa seleção
                    self.load_resources()
                    self.clear_form()
                    self.set_form_state('new')
                else:
                    show_error_dialog(self.window, "Erro", "Falha ao excluir recurso. O recurso pode estar sendo usado por outro processo.")
            except Exception as e:
                print(f"Erro na exclusão: {str(e)}")
                show_error_dialog(self.window, "Erro", f"Erro ao excluir recurso:\n{str(e)}")
        else:
            print("Exclusão cancelada pelo usuário")
    
    def clear_form(self):
        """Limpa formulário"""
        self.name_entry.delete(0, 'end')
        self.description_entry.delete('1.0', 'end')
        self.code_entry.delete(0, 'end')
        self.location_entry.delete(0, 'end')
        if self.category_combo.cget("values"):
            self.category_combo.set(self.category_combo.cget("values")[0])
        self.status_combo.set('ativo')
    
    def set_form_state(self, state):
        """Define estado do formulário (new, view, edit)"""
        if state == 'new':
            # Formulário vazio, apenas botão "Novo" habilitado
            self.new_button.configure(state='normal')
            self.save_button.configure(state='disabled')
            self.edit_button.configure(state='disabled')
            self.delete_button.configure(state='disabled')
            self._set_form_fields_state('disabled')
            
        elif state == 'view':
            # Visualizando recurso, botões "Editar" e "Excluir" habilitados
            self.new_button.configure(state='normal')
            self.save_button.configure(state='disabled')
            self.edit_button.configure(state='normal')
            self.delete_button.configure(state='normal')
            self._set_form_fields_state('disabled')
            
        elif state == 'edit':
            # Editando, apenas botão "Salvar" habilitado
            self.new_button.configure(state='normal')
            self.save_button.configure(state='normal')
            self.edit_button.configure(state='disabled')
            self.delete_button.configure(state='disabled')
            self._set_form_fields_state('normal')
    
    def _set_form_fields_state(self, state):
        """Define estado dos campos do formulário"""
        self.name_entry.configure(state=state)
        self.description_entry.configure(state=state)
        self.category_combo.configure(state=state)
        self.code_entry.configure(state=state)
        self.location_entry.configure(state=state)
        self.status_combo.configure(state=state)
    
    def run(self):
        """Executa a janela"""
        self.window.wait_window()
