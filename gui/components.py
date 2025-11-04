"""
Componentes reutilizáveis da interface gráfica
"""
import customtkinter as ctk
from config import COLORS


class WayneButton(ctk.CTkButton):
    """Botão customizado com o tema Wayne Industries"""
    
    def __init__(self, master, **kwargs):
        # Configurações padrão do tema Wayne
        default_config = {
            'fg_color': COLORS['primary'],
            'hover_color': COLORS['secondary'],
            'text_color': COLORS['accent'],
            'font': ('Arial', 12, 'bold'),
            'corner_radius': 8,
            'height': 40
        }
        
        # Mescla configurações padrão com as fornecidas
        default_config.update(kwargs)
        
        super().__init__(master, **default_config)


class WayneFrame(ctk.CTkFrame):
    """Frame customizado com o tema Wayne Industries"""
    
    def __init__(self, master, **kwargs):
        default_config = {
            'fg_color': COLORS['secondary'],
            'corner_radius': 10,
            'border_width': 2,
            'border_color': COLORS['accent']
        }
        
        default_config.update(kwargs)
        super().__init__(master, **default_config)


class WayneEntry(ctk.CTkEntry):
    """Campo de entrada customizado"""
    
    def __init__(self, master, **kwargs):
        default_config = {
            'fg_color': COLORS['light'],
            'text_color': COLORS['dark'],
            'placeholder_text_color': COLORS['secondary'],
            'border_color': COLORS['accent'],
            'font': ('Arial', 12),
            'height': 35
        }
        
        default_config.update(kwargs)
        super().__init__(master, **default_config)


class WayneLabel(ctk.CTkLabel):
    """Label customizada"""
    
    def __init__(self, master, **kwargs):
        default_config = {
            'text_color': COLORS['accent'],
            'font': ('Arial', 12, 'bold')
        }
        
        default_config.update(kwargs)
        super().__init__(master, **default_config)


class StatusBar(ctk.CTkFrame):
    """Barra de status personalizada"""
    
    def __init__(self, master):
        super().__init__(master, height=30, fg_color=COLORS['primary'])
        
        # Label para mostrar informações de status
        self.status_label = WayneLabel(
            self, 
            text="Pronto", 
            font=('Arial', 10),
            text_color=COLORS['light']
        )
        self.status_label.pack(side='left', padx=10, pady=5)
        
        # Label para mostrar usuário logado
        self.user_label = WayneLabel(
            self, 
            text="", 
            font=('Arial', 10),
            text_color=COLORS['accent']
        )
        self.user_label.pack(side='right', padx=10, pady=5)
    
    def set_status(self, message: str):
        """Define a mensagem de status"""
        self.status_label.configure(text=message)
    
    def set_user(self, user_name: str, user_role: str):
        """Define informações do usuário logado"""
        self.user_label.configure(text=f"Usuário: {user_name} ({user_role})")


class ConfirmDialog(ctk.CTkToplevel):
    """Dialog de confirmação personalizado"""
    
    def __init__(self, parent, title: str, message: str):
        super().__init__(parent)
        
        self.result = False
        self.title(title)
        self.geometry("400x200")
        self.resizable(False, False)
        
        # Centraliza a janela
        self.transient(parent)
        self.grab_set()
        
        # Frame principal
        main_frame = WayneFrame(self)
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Mensagem
        message_label = WayneLabel(
            main_frame, 
            text=message, 
            font=('Arial', 12),
            wraplength=350
        )
        message_label.pack(pady=20)
        
        # Botões
        button_frame = ctk.CTkFrame(main_frame, fg_color='transparent')
        button_frame.pack(pady=20)
        
        WayneButton(
            button_frame, 
            text="Sim", 
            command=self._confirm,
            fg_color=COLORS['success']
        ).pack(side='left', padx=10)
        
        WayneButton(
            button_frame, 
            text="Cancelar", 
            command=self._cancel,
            fg_color=COLORS['danger']
        ).pack(side='right', padx=10)
        
        # Centraliza na tela
        self.center_window()
    
    def center_window(self):
        """Centraliza a janela na tela"""
        self.update_idletasks()
        x = (self.winfo_screenwidth() // 2) - (400 // 2)
        y = (self.winfo_screenheight() // 2) - (200 // 2)
        self.geometry(f"400x200+{x}+{y}")
    
    def _confirm(self):
        self.result = True
        self.destroy()
    
    def _cancel(self):
        self.result = False
        self.destroy()


def show_error_dialog(parent, title: str, message: str):
    """Mostra um dialog de erro"""
    dialog = ctk.CTkToplevel(parent)
    dialog.title(title)
    dialog.geometry("400x150")
    dialog.resizable(False, False)
    dialog.transient(parent)
    dialog.grab_set()
    
    # Centraliza
    dialog.update_idletasks()
    x = (dialog.winfo_screenwidth() // 2) - (400 // 2)
    y = (dialog.winfo_screenheight() // 2) - (150 // 2)
    dialog.geometry(f"400x150+{x}+{y}")
    
    # Conteúdo
    frame = WayneFrame(dialog)
    frame.pack(fill='both', expand=True, padx=20, pady=20)
    
    WayneLabel(frame, text=message, wraplength=350, font=('Arial', 12)).pack(pady=20)
    
    WayneButton(
        frame, 
        text="OK", 
        command=dialog.destroy,
        fg_color=COLORS['danger']
    ).pack(pady=10)


def show_info_dialog(parent, title: str, message: str):
    """Mostra um dialog informativo"""
    dialog = ctk.CTkToplevel(parent)
    dialog.title(title)
    dialog.geometry("400x150")
    dialog.resizable(False, False)
    dialog.transient(parent)
    dialog.grab_set()
    
    # Centraliza
    dialog.update_idletasks()
    x = (dialog.winfo_screenwidth() // 2) - (400 // 2)
    y = (dialog.winfo_screenheight() // 2) - (150 // 2)
    dialog.geometry(f"400x150+{x}+{y}")
    
    # Conteúdo
    frame = WayneFrame(dialog)
    frame.pack(fill='both', expand=True, padx=20, pady=20)
    
    WayneLabel(frame, text=message, wraplength=350, font=('Arial', 12)).pack(pady=20)
    
    WayneButton(
        frame, 
        text="OK", 
        command=dialog.destroy,
        fg_color=COLORS['info']
    ).pack(pady=10)
