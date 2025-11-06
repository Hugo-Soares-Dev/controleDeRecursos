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


class ConfirmDialog:
    """Dialog de confirmação usando tkinter nativo"""
    
    def __init__(self, parent, title: str, message: str):
        from tkinter import messagebox
        
        # Estratégia mais agressiva para garantir que o diálogo apareça na frente
        if parent:
            try:
                # Salva o estado original da janela pai
                original_topmost = parent.attributes('-topmost')
                
                # Força a janela pai para o topo temporariamente
                parent.attributes('-topmost', True)
                parent.focus_force()
                parent.lift()
                parent.update()  # Força atualização imediata
                
                # Usa messagebox com a janela pai como parent
                self.result = messagebox.askyesno(title, message, parent=parent)
                
                # Restaura o estado original da janela pai
                parent.attributes('-topmost', original_topmost)
                
            except Exception:
                # Fallback: usa messagebox sem parent específico
                self.result = messagebox.askyesno(title, message)
        else:
            # Se não há parent, usa messagebox direto
            self.result = messagebox.askyesno(title, message)
    
    def wait_window(self):
        """Compatibilidade - não precisa fazer nada pois messagebox já é modal"""
        pass


def show_error_dialog(parent, title: str, message: str):
    """Mostra um dialog de erro usando tkinter nativo"""
    print(f"DEBUG: Criando dialog de erro - Title: {title}, Message: {message}")
    
    from tkinter import messagebox
    
    # Estratégia mais agressiva para garantir que o diálogo apareça na frente
    if parent:
        try:
            # Salva o estado original da janela pai
            original_topmost = parent.attributes('-topmost')
            
            # Força a janela pai para o topo temporariamente
            parent.attributes('-topmost', True)
            parent.focus_force()
            parent.lift()
            parent.update()  # Força atualização imediata
            
            # Usa messagebox com a janela pai como parent
            messagebox.showerror(title, message, parent=parent)
            
            # Restaura o estado original da janela pai
            parent.attributes('-topmost', original_topmost)
            
        except Exception:
            # Fallback: usa messagebox sem parent específico
            messagebox.showerror(title, message)
    else:
        # Se não há parent, usa messagebox direto
        messagebox.showerror(title, message)
    
    print("DEBUG: Dialog de erro fechado")


def show_info_dialog(parent, title: str, message: str):
    """Mostra um dialog informativo usando tkinter nativo"""
    print(f"DEBUG: Criando dialog de info - Title: {title}, Message: {message}")
    
    from tkinter import messagebox
    
    # Estratégia mais agressiva para garantir que o diálogo apareça na frente
    if parent:
        try:
            # Salva o estado original da janela pai
            original_topmost = parent.attributes('-topmost')
            
            # Força a janela pai para o topo temporariamente
            parent.attributes('-topmost', True)
            parent.focus_force()
            parent.lift()
            parent.update()  # Força atualização imediata
            
            # Usa messagebox com a janela pai como parent
            messagebox.showinfo(title, message, parent=parent)
            
            # Restaura o estado original da janela pai
            parent.attributes('-topmost', original_topmost)
            
        except Exception:
            # Fallback: usa messagebox sem parent específico
            messagebox.showinfo(title, message)
    else:
        # Se não há parent, usa messagebox direto
        messagebox.showinfo(title, message)
    
    print("DEBUG: Dialog de info fechado")
