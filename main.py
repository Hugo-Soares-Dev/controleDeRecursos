"""
Sistema de Gerenciamento de Segurança - Indústrias Wayne
Ponto de entrada da aplicação
"""
import sys
import os

# Adiciona o diretório raiz ao path para imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from gui.login_window import LoginWindow
from gui.main_window import MainWindow


class WayneSecurityApp:
    """Classe principal da aplicação"""
    
    def __init__(self):
        self.current_user = None
    
    def run(self):
        """Executa a aplicação"""
        print("Iniciando Sistema de Segurança Wayne Industries...")
        
        try:
            # Mostra tela de login
            login_window = LoginWindow()
            self.current_user = login_window.run()
            
            # Se o usuário foi autenticado, abre a tela principal
            if self.current_user:
                print(f"Login realizado: {self.current_user.nome_completo}")
                
                main_window = MainWindow(self.current_user)
                main_window.run()
                
                print("Aplicação encerrada.")
            else:
                print("Login cancelado pelo usuário.")
                
        except KeyboardInterrupt:
            print("\nAplicação interrompida pelo usuário.")
        except Exception as e:
            print(f"Erro na aplicação: {str(e)}")
            import traceback
            traceback.print_exc()


def main():
    """Função principal"""
    app = WayneSecurityApp()
    app.run()


if __name__ == "__main__":
    main()
