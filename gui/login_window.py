"""
Tela de Login do Sistema de Segurança Wayne Industries
"""
import customtkinter as ctk
from config import APP_NAME, COLORS
from gui.components import WayneButton, WayneEntry, WayneLabel, WayneFrame
from services.auth_service import auth_service


class LoginWindow:
    """Janela de login da aplicação"""
    
    def __init__(self):
        # Configuração do CustomTkinter
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        # Janela principal
        self.window = ctk.CTk()
        self.window.title(f"{APP_NAME} - Login")
        self.window.geometry("500x400")
        self.window.resizable(False, False)
        
        # Centralizar janela
        self.center_window()
        
        # Variável para armazenar usuário autenticado
        self.authenticated_user = None
        
        # Criar interface
        self.create_widgets()
        
        # Configurar eventos
        self.setup_events()
    
    def center_window(self):
        """Centraliza a janela na tela"""
        self.window.update_idletasks()
        width = 500
        height = 400
        x = (self.window.winfo_screenwidth() // 2) - (width // 2)
        y = (self.window.winfo_screenheight() // 2) - (height // 2)
        self.window.geometry(f"{width}x{height}+{x}+{y}")
    
    def create_widgets(self):
        """Cria os widgets da interface"""
        
        # Frame principal
        self.main_frame = WayneFrame(self.window)
        self.main_frame.pack(fill='both', expand=True, padx=40, pady=40)
        
        # Logo/Título
        self.title_label = ctk.CTkLabel(
            self.main_frame,
            text="WAYNE INDUSTRIES",
            font=('Arial', 24, 'bold'),
            text_color=COLORS['accent']
        )
        self.title_label.pack(pady=(20, 10))
        
        # Subtítulo
        self.subtitle_label = WayneLabel(
            self.main_frame,
            text="Sistema de Gerenciamento de Segurança",
            font=('Arial', 14)
        )
        self.subtitle_label.pack(pady=(0, 30))
        
        # Frame do formulário
        self.form_frame = ctk.CTkFrame(
            self.main_frame, 
            fg_color='transparent'
        )
        self.form_frame.pack(pady=20, padx=20, fill='x')
        
        # Campo usuário
        self.username_label = WayneLabel(
            self.form_frame, 
            text="Usuário:"
        )
        self.username_label.pack(anchor='w', pady=(0, 5))
        
        self.username_entry = WayneEntry(
            self.form_frame,
            placeholder_text="Digite seu nome de usuário"
        )
        self.username_entry.pack(fill='x', pady=(0, 15))
        
        # Campo senha
        self.password_label = WayneLabel(
            self.form_frame, 
            text="Senha:"
        )
        self.password_label.pack(anchor='w', pady=(0, 5))
        
        self.password_entry = WayneEntry(
            self.form_frame,
            placeholder_text="Digite sua senha",
            show="*"
        )
        self.password_entry.pack(fill='x', pady=(0, 25))
        
        # Botão login
        self.login_button = WayneButton(
            self.form_frame,
            text="ENTRAR",
            command=self.perform_login,
            height=45,
            font=('Arial', 14, 'bold')
        )
        self.login_button.pack(fill='x', pady=(0, 15))
        
        # Label de status
        self.status_label = WayneLabel(
            self.form_frame,
            text="",
            font=('Arial', 10),
            text_color=COLORS['danger']
        )
        self.status_label.pack()
        
        # Informações de login padrão (apenas para desenvolvimento)
        self.info_frame = ctk.CTkFrame(
            self.main_frame,
            fg_color='transparent'
        )
        self.info_frame.pack(pady=20)
        
        info_text = """Usuários de teste:
admin / admin123 (Admin de Segurança)
gerente1 / gerente123 (Gerente)
func1 / func123 (Funcionário)"""
        
        self.info_label = ctk.CTkLabel(
            self.info_frame,
            text=info_text,
            font=('Arial', 9),
            text_color=COLORS['secondary'],
            justify='left'
        )
        self.info_label.pack()
    
    def setup_events(self):
        """Configura eventos da interface"""
        # Enter no campo de senha faz login
        self.password_entry.bind('<Return>', lambda e: self.perform_login())
        
        # Enter no campo de usuário move para senha
        self.username_entry.bind('<Return>', lambda e: self.password_entry.focus())
        
        # Focus inicial no campo usuário
        self.window.after(100, self.username_entry.focus)
    
    def perform_login(self):
        """Executa o processo de autenticação"""
        username = self.username_entry.get().strip()
        password = self.password_entry.get()
        
        # Validações básicas
        if not username:
            self.show_error("Digite o nome de usuário")
            return
        
        if not password:
            self.show_error("Digite a senha")
            return
        
        # Desabilita botão durante autenticação
        self.login_button.configure(state='disabled', text='Autenticando...')
        self.status_label.configure(text="Verificando credenciais...")
        
        # Atualiza interface
        self.window.update()
        
        try:
            # Tenta autenticar
            user = auth_service.authenticate(username, password)
            
            if user:
                self.authenticated_user = user
                self.status_label.configure(
                    text=f"Login realizado! Bem-vindo, {user.nome_completo}",
                    text_color=COLORS['success']
                )
                
                # Fecha a janela após um breve delay
                self.window.after(1000, self.window.quit)
            else:
                self.show_error("Usuário ou senha incorretos")
        
        except Exception as e:
            self.show_error(f"Erro na autenticação: {str(e)}")
        
        finally:
            # Reabilita botão
            self.login_button.configure(state='normal', text='ENTRAR')
    
    def show_error(self, message: str):
        """Exibe mensagem de erro"""
        self.status_label.configure(
            text=message, 
            text_color=COLORS['danger']
        )
        
        # Limpa a mensagem após 5 segundos
        self.window.after(5000, lambda: self.status_label.configure(text=""))
    
    def run(self):
        """Executa a janela de login"""
        self.window.mainloop()
        return self.authenticated_user


if __name__ == "__main__":
    # Teste da tela de login
    login = LoginWindow()
    user = login.run()
    if user:
        print(f"Usuário autenticado: {user.nome_completo} ({user.nivel_acesso.nome})")
    else:
        print("Login cancelado")
