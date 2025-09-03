from tkinter import ttk


class AppStyles:
    @staticmethod
    def setup_styles():
        style = ttk.Style()
        style.theme_use('clam')
        
        style.configure('Title.TLabel', 
                       font=('Arial', 20, 'bold'),
                       background='#f0f0f0',
                       foreground='#2c3e50')
        
        style.configure('Subtitle.TLabel',
                       font=('Arial', 12, 'bold'),
                       background='#f0f0f0',
                       foreground='#34495e')
        
        style.configure('Task.TFrame',
                       background='white',
                       relief='raised',
                       borderwidth=1)
        
        style.configure('Add.TButton',
                       font=('Arial', 11, 'bold'),
                       background='#3498db',
                       foreground='white')
        
        style.configure('Delete.TButton',
                       font=('Arial', 10),
                       background='#e74c3c',
                       foreground='white')
        
        style.configure('Complete.TButton',
                       font=('Arial', 10),
                       background='#27ae60',
                       foreground='white')
        
        style.configure('Edit.TButton',
                       font=('Arial', 10),
                       background='#f39c12',
                       foreground='white')
        
        style.configure('Clear.TButton',
                       font=('Arial', 10),
                       background='#95a5a6',
                       foreground='white')


class Colors:
    PRIMARY = '#3498db'
    SUCCESS = '#27ae60'
    DANGER = '#e74c3c'
    WARNING = '#f39c12'
    INFO = '#17a2b8'
    SECONDARY = '#95a5a6'
    DARK = '#2c3e50'
    LIGHT = '#ecf0f1'
    WHITE = '#ffffff'
    BACKGROUND = '#f0f0f0'