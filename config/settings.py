"""
Konfiguracja aplikacji ToDoList
"""

import os


class AppConfig:
    """Główna konfiguracja aplikacji"""
    
    APP_NAME = "Professional ToDoList"
    VERSION = "2.0.0"
    AUTHOR = "Claude Assistant"
    
    DEFAULT_DATA_FILE = "tasks.json"
    
    WINDOW_GEOMETRY = "900x700"
    MIN_WINDOW_SIZE = (600, 400)
    
    THEME = "clam"
    
    COLORS = {
        'primary': '#3498db',
        'success': '#27ae60',
        'danger': '#e74c3c',
        'warning': '#f39c12',
        'info': '#17a2b8',
        'secondary': '#95a5a6',
        'dark': '#2c3e50',
        'light': '#ecf0f1',
        'white': '#ffffff',
        'background': '#f0f0f0'
    }
    
    FONTS = {
        'title': ('Arial', 20, 'bold'),
        'subtitle': ('Arial', 12, 'bold'),
        'normal': ('Arial', 11),
        'small': ('Arial', 10),
        'tiny': ('Arial', 9)
    }


class DatabaseConfig:
    """Konfiguracja bazy danych (plików)"""
    
    DATA_DIR = "data"
    BACKUP_DIR = os.path.join(DATA_DIR, "backups")
    
    AUTO_BACKUP = True
    BACKUP_INTERVAL_HOURS = 24
    MAX_BACKUPS = 7
    
    @classmethod
    def ensure_directories(cls):
        """Tworzy niezbędne katalogi jeśli nie istnieją"""
        os.makedirs(cls.DATA_DIR, exist_ok=True)
        if cls.AUTO_BACKUP:
            os.makedirs(cls.BACKUP_DIR, exist_ok=True)


class UIConfig:
    """Konfiguracja interfejsu użytkownika"""
    
    TASK_LIST_MAX_HEIGHT = 500
    TASK_DESCRIPTION_MAX_LENGTH = 500
    TASK_TITLE_MAX_LENGTH = 200
    
    SCROLL_STEP = 3
    
    CONFIRMATION_DIALOGS = True
    SUCCESS_NOTIFICATIONS = True
    
    DEFAULT_FILTER = "all"  # all, pending, completed


class DebugConfig:
    """Konfiguracja debugowania"""
    
    DEBUG_MODE = False
    LOG_LEVEL = "INFO"  # DEBUG, INFO, WARNING, ERROR
    LOG_FILE = "todolist.log"
    
    ENABLE_PERFORMANCE_MONITORING = False