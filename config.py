"""
Configurações gerais da aplicação
"""
import os

# Configurações do Banco de Dados
DATABASE_PATH = os.path.join(os.path.dirname(__file__), 'data', 'seguranca_wayne.db')

# Configurações da Interface
APP_NAME = "Sistema de Segurança - Indústrias Wayne"
APP_VERSION = "1.0.0"
WINDOW_SIZE = "1200x800"
MIN_WINDOW_SIZE = (800, 600)

# Configurações de Segurança
PASSWORD_MIN_LENGTH = 6
SESSION_TIMEOUT = 3600  # 1 hora em segundos

# Cores do Tema Wayne Industries
COLORS = {
    'primary': '#1a1a1a',      # Preto Wayne
    'secondary': '#2d2d2d',    # Cinza escuro
    'accent': '#ffd700',       # Dourado Wayne
    'success': '#28a745',
    'warning': '#ffc107',
    'danger': '#dc3545',
    'info': '#17a2b8',
    'light': '#f8f9fa',
    'dark': '#343a40'
}

# Configurações de Log
LOG_LEVEL = 'INFO'
LOG_FILE = os.path.join(os.path.dirname(__file__), 'logs', 'app.log')
