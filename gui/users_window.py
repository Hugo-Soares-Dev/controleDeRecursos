"""
Tela de Gerenciamento de Usuários do Sistema Wayne Industries
"""
import customtkinter as ctk
from tkinter import ttk
from config import COLORS
from gui.components import WayneButton, WayneEntry, WayneLabel, WayneFrame, ConfirmDialog, show_error_dialog, show_info_dialog
from services.auth_service import auth_service


class UsersWindow:
    """Janela de gerenciamento de usuários"""
    
    def __init__(self, user):
        self.user = user
        self.selected_user = None
        
        # Janela
        self.window = ctk.CTkToplevel()
        self.window.title("Gerenciar Usuários - Wayne Industries")
        self.window.geometry("1100x700")
        self.window.resizable(True, True)
        
        # Centralizar
        self.center_window()
        
        # Criar interface
        self.create_widgets()
        
        # Carregar dados
        self.load_users()
        self.load_access_levels()
    
    def center_window(self):
        """Centraliza a janela"""
        self.window.update_idletasks()
        width = 1100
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
            text="GERENCIAMENTO DE USUÁRIOS",
            font=('Arial', 18, 'bold'),
            text_color=COLORS['accent']
        )
        title_label.pack(pady=15)
        
        # Frame principal
        main_frame = ctk.CTkFrame(self.window)
        main_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Frame esquerdo - Lista de usuários
        self.create_users_list(main_frame)
        
        # Frame direito - Formulário
        self.create_user_form(main_frame)
    
    def create_users_list(self, parent):
        """Cria a lista de usuários"""
        list_frame = WayneFrame(parent)
        list_frame.pack(side='left', fill='both', expand=True, padx=(10, 5), pady=10)
        
        # Título e controles
        controls_frame = ctk.CTkFrame(list_frame, fg_color='transparent')
        controls_frame.pack(fill='x', padx=10, pady=10)
        
        WayneLabel(controls_frame, text="USUÁRIOS DO SISTEMA", font=('Arial', 14, 'bold')).pack(side='left')
        
        # Botão atualizar
        WayneButton(
            controls_frame,
            text="Atualizar",
            command=self.load_users,
            width=100,
            height=30
        ).pack(side='right', padx=5)
        
        # Campo de busca
        search_frame = ctk.CTkFrame(list_frame, fg_color='transparent')
        search_frame.pack(fill='x', padx=10, pady=5)
        
        WayneLabel(search_frame, text="Buscar:").pack(side='left', padx=(0, 5))
        
        self.search_entry = WayneEntry(search_frame, placeholder_text="Digite para buscar...")
        self.search_entry.pack(side='left', fill='x', expand=True)
        self.search_entry.bind('<KeyRelease>', self.on_search)
        
        # Tabela de usuários
        table_frame = ctk.CTkFrame(list_frame)
        table_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(table_frame)
        scrollbar.pack(side='right', fill='y')
        
        # Treeview
        self.users_tree = ttk.Treeview(
            table_frame,
            columns=('ID', 'Username', 'Nome', 'Email', 'Nível', 'Ativo'),
            show='headings',
            yscrollcommand=scrollbar.set
        )
        
        # Configurar colunas
        self.users_tree.heading('ID', text='ID')
        self.users_tree.heading('Username', text='Login')
        self.users_tree.heading('Nome', text='Nome Completo')
        self.users_tree.heading('Email', text='Email')
        self.users_tree.heading('Nível', text='Nível')
        self.users_tree.heading('Ativo', text='Status')
        
        self.users_tree.column('ID', width=50)
        self.users_tree.column('Username', width=100)
        self.users_tree.column('Nome', width=200)
        self.users_tree.column('Email', width=180)
        self.users_tree.column('Nível', width=120)
        self.users_tree.column('Ativo', width=80)
        
        self.users_tree.pack(fill='both', expand=True)
        scrollbar.config(command=self.users_tree.yview)
        
        # Bind eventos
        self.users_tree.bind('<<TreeviewSelect>>', self.on_user_select)
        self.users_tree.bind('<Double-1>', self.on_user_double_click)
    
    def create_user_form(self, parent):
        """Cria o formulário de usuários"""
        form_frame = WayneFrame(parent)
        form_frame.pack(side='right', fill='y', padx=(5, 10), pady=10)
        form_frame.configure(width=350)
        form_frame.pack_propagate(False)
        
        # Título
        title_label = WayneLabel(
            form_frame,
            text="DETALHES DO USUÁRIO",
            font=('Arial', 14, 'bold')
        )
        title_label.pack(pady=(15, 20))
        
        # Formulário
        form_content = ctk.CTkScrollableFrame(form_frame)
        form_content.pack(fill='both', expand=True, padx=15, pady=10)
        
        # Campo Username
        WayneLabel(form_content, text="Username (Login):").pack(anchor='w', pady=(10, 5))
        self.username_entry = WayneEntry(form_content, width=300)
        self.username_entry.pack(pady=(0, 10))
        
        # Campo Nome Completo
        WayneLabel(form_content, text="Nome Completo:").pack(anchor='w', pady=(0, 5))
        self.fullname_entry = WayneEntry(form_content, width=300)
        self.fullname_entry.pack(pady=(0, 10))
        
        # Campo Email
        WayneLabel(form_content, text="Email:").pack(anchor='w', pady=(0, 5))
        self.email_entry = WayneEntry(form_content, width=300)
        self.email_entry.pack(pady=(0, 10))
        
        # Campo Senha
        WayneLabel(form_content, text="Senha:").pack(anchor='w', pady=(0, 5))
        self.password_entry = WayneEntry(form_content, width=300, show="*")
        self.password_entry.pack(pady=(0, 5))
        
        # Nota sobre senha
        nota_label = ctk.CTkLabel(
            form_content,
            text="* Deixe vazio para manter senha atual",
            font=('Arial', 10),
            text_color='gray'
        )
        nota_label.pack(pady=(0, 10))
        
        # Campo Nível de Acesso
        WayneLabel(form_content, text="Nível de Acesso:").pack(anchor='w', pady=(0, 5))
        self.level_combo = ctk.CTkComboBox(form_content, width=300)
        self.level_combo.pack(pady=(0, 10))
        
        # Campo Status Ativo
        self.active_var = ctk.BooleanVar(value=True)
        self.active_checkbox = ctk.CTkCheckBox(
            form_content,
            text="Usuário Ativo",
            variable=self.active_var
        )
        self.active_checkbox.pack(pady=(0, 20))
        
        # Botões
        buttons_frame = ctk.CTkFrame(form_content, fg_color='transparent')
        buttons_frame.pack(fill='x', pady=10)
        
        self.new_button = WayneButton(
            buttons_frame,
            text="Novo",
            command=self.new_user,
            fg_color=COLORS['info'],
            width=140
        )
        self.new_button.pack(side='left', padx=(0, 5))
        
        self.save_button = WayneButton(
            buttons_frame,
            text="Salvar",
            command=self.save_user,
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
            command=self.edit_user,
            fg_color=COLORS['warning'],
            width=140
        )
        self.edit_button.pack(side='left', padx=(0, 5))
        
        self.delete_button = WayneButton(
            buttons_frame2,
            text="Excluir",
            command=self.delete_user,
            fg_color=COLORS['danger'],
            width=140
        )
        self.delete_button.pack(side='right', padx=(5, 0))
        
        # Inicialmente desabilita botões de edição
        self.set_form_state('new')
    
    def load_users(self):
        """Carrega usuários na tabela"""
        # Limpa tabela
        for item in self.users_tree.get_children():
            self.users_tree.delete(item)
        
        try:
            users = auth_service.get_all_users()
            
            for user in users:
                status = "Ativo" if user['ativo'] else "Inativo"
                self.users_tree.insert('', 'end', values=(
                    user['id'],
                    user['username'],
                    user['nome_completo'],
                    user['email'] or 'N/A',
                    user['nivel_nome'].title(),
                    status
                ))
        except Exception as e:
            show_error_dialog(self.window, "Erro", f"Erro ao carregar usuários: {str(e)}")
    
    def load_access_levels(self):
        """Carrega níveis de acesso no combobox"""
        try:
            levels = auth_service.get_niveis_acesso()
            level_names = [level['nome'] for level in levels]
            self.level_combo.configure(values=level_names)
            if level_names:
                self.level_combo.set(level_names[0])
        except Exception as e:
            show_error_dialog(self.window, "Erro", f"Erro ao carregar níveis: {str(e)}")
    
    def on_search(self, event):
        """Realiza busca de usuários"""
        search_term = self.search_entry.get().lower()
        
        # Limpa tabela
        for item in self.users_tree.get_children():
            self.users_tree.delete(item)
        
        try:
            users = auth_service.get_all_users()
            
            for user in users:
                # Verifica se o termo de busca está em algum campo
                if (search_term in user['username'].lower() or
                    search_term in user['nome_completo'].lower() or
                    search_term in (user['email'] or '').lower() or
                    search_term in user['nivel_nome'].lower()):
                    
                    status = "Ativo" if user['ativo'] else "Inativo"
                    self.users_tree.insert('', 'end', values=(
                        user['id'],
                        user['username'],
                        user['nome_completo'],
                        user['email'] or 'N/A',
                        user['nivel_nome'].title(),
                        status
                    ))
        except Exception as e:
            show_error_dialog(self.window, "Erro", f"Erro na busca: {str(e)}")
    
    def on_user_select(self, event):
        """Evento de seleção de usuário"""
        selection = self.users_tree.selection()
        if selection:
            item = self.users_tree.item(selection[0])
            user_id = item['values'][0]
            self.load_user_details(user_id)
    
    def on_user_double_click(self, event):
        """Evento de duplo clique - edita usuário"""
        self.edit_user()
    
    def load_user_details(self, user_id):
        """Carrega detalhes de um usuário no formulário"""
        try:
            user = auth_service.get_user_by_id(user_id)
            if user:
                self.selected_user = user
                
                # Preenche formulário
                self.username_entry.delete(0, 'end')
                self.username_entry.insert(0, user.username)
                
                self.fullname_entry.delete(0, 'end')
                self.fullname_entry.insert(0, user.nome_completo)
                
                self.email_entry.delete(0, 'end')
                self.email_entry.insert(0, user.email or '')
                
                self.password_entry.delete(0, 'end')  # Sempre vazio para segurança
                
                self.level_combo.set(user.nivel_acesso.nome)
                self.active_var.set(user.ativo)
                
                self.set_form_state('view')
        except Exception as e:
            show_error_dialog(self.window, "Erro", f"Erro ao carregar usuário: {str(e)}")
    
    def new_user(self):
        """Prepara formulário para novo usuário"""
        self.clear_form()
        self.selected_user = None
        self.set_form_state('edit')
    
    def edit_user(self):
        """Habilita edição do usuário selecionado"""
        if self.selected_user:
            self.set_form_state('edit')
        else:
            show_info_dialog(self.window, "Aviso", "Selecione um usuário para editar")
    
    def save_user(self):
        """Salva usuário (novo ou editado)"""
        try:
            # Validações
            username = self.username_entry.get().strip()
            if not username:
                show_error_dialog(self.window, "Erro", "Username é obrigatório")
                return
            
            fullname = self.fullname_entry.get().strip()
            if not fullname:
                show_error_dialog(self.window, "Erro", "Nome completo é obrigatório")
                return
            
            email = self.email_entry.get().strip()
            password = self.password_entry.get().strip()
            level_name = self.level_combo.get()
            is_active = self.active_var.get()
            
            # Busca ID do nível de acesso
            levels = auth_service.get_niveis_acesso()
            level_id = next((level['id'] for level in levels if level['nome'] == level_name), None)
            
            if not level_id:
                show_error_dialog(self.window, "Erro", "Nível de acesso inválido")
                return
            
            if self.selected_user:
                # Atualizar usuário existente
                if password:
                    # Atualizar com nova senha
                    success = auth_service.update_user_with_password(
                        self.selected_user.id, username, fullname, email, 
                        level_id, password, is_active
                    )
                else:
                    # Atualizar sem alterar senha
                    success = auth_service.update_user(
                        self.selected_user.id, username, fullname, email, 
                        level_id, is_active
                    )
                
                if success:
                    message = "Usuário atualizado com sucesso!"
                else:
                    show_error_dialog(self.window, "Erro", "Falha ao atualizar usuário")
                    return
            else:
                # Criar novo usuário
                if not password:
                    show_error_dialog(self.window, "Erro", "Senha é obrigatória para novo usuário")
                    return
                
                new_user = auth_service.create_user(username, password, fullname, email, level_id)
                if new_user:
                    message = "Usuário criado com sucesso!"
                else:
                    show_error_dialog(self.window, "Erro", "Falha ao criar usuário")
                    return
            
            show_info_dialog(self.window, "Sucesso", message)
            self.load_users()
            self.clear_form()
            self.set_form_state('new')
                
        except Exception as e:
            show_error_dialog(self.window, "Erro", f"Erro ao salvar: {str(e)}")
    
    def delete_user(self):
        """Exclui usuário selecionado"""
        if not self.selected_user:
            show_info_dialog(self.window, "Aviso", "Selecione um usuário para excluir")
            return
        
        # Não permite excluir o próprio usuário
        if self.selected_user.id == self.user.id:
            show_error_dialog(self.window, "Erro", "Você não pode excluir seu próprio usuário")
            return
        
        dialog = ConfirmDialog(
            self.window,
            "Confirmar Exclusão",
            f"Tem certeza que deseja excluir o usuário '{self.selected_user.username}'?"
        )
        dialog.wait_window()
        
        if dialog.result:
            try:
                success = auth_service.delete_user(self.selected_user.id)
                if success:
                    show_info_dialog(self.window, "Sucesso", "Usuário excluído com sucesso!")
                    self.load_users()
                    self.clear_form()
                    self.set_form_state('new')
                else:
                    show_error_dialog(self.window, "Erro", "Falha ao excluir usuário")
            except Exception as e:
                show_error_dialog(self.window, "Erro", f"Erro ao excluir: {str(e)}")
    
    def clear_form(self):
        """Limpa formulário"""
        self.username_entry.delete(0, 'end')
        self.fullname_entry.delete(0, 'end')
        self.email_entry.delete(0, 'end')
        self.password_entry.delete(0, 'end')
        if self.level_combo.cget("values"):
            self.level_combo.set(self.level_combo.cget("values")[0])
        self.active_var.set(True)
    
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
            # Visualizando usuário, botões "Editar" e "Excluir" habilitados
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
        self.username_entry.configure(state=state)
        self.fullname_entry.configure(state=state)
        self.email_entry.configure(state=state)
        self.password_entry.configure(state=state)
        self.level_combo.configure(state=state)
        self.active_checkbox.configure(state=state)
    
    def run(self):
        """Executa a janela"""
        self.window.wait_window()
