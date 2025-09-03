import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from typing import Optional

from managers.task_manager import TaskManager
from models.task import Task
from gui.styles import AppStyles
from gui.components import TaskWidget, TaskInputForm, StatsDisplay


class TodoGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("ToDoLista - Professional Task Manager")
        self.root.geometry("900x700")
        self.root.configure(bg='#f0f0f0')
        
        self.task_manager = TaskManager()
        
        self.setup_styles()
        self.create_widgets()
        self.refresh_task_list()
        
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
    
    def setup_styles(self):
        AppStyles.setup_styles()
    
    def create_widgets(self):
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(2, weight=1)
        
        self.create_header(main_frame)
        self.create_input_form(main_frame)
        self.create_task_list(main_frame)
        self.create_footer(main_frame)
    
    def create_header(self, parent):
        header_frame = ttk.Frame(parent)
        header_frame.grid(row=0, column=0, columnspan=3, pady=(0, 30))
        
        title_label = ttk.Label(header_frame, text="🗂️ Professional ToDoLista", style='Title.TLabel')
        title_label.pack()
        
        subtitle_label = ttk.Label(header_frame, text="Zarządzaj swoimi zadaniami efektywnie", style='Subtitle.TLabel')
        subtitle_label.pack(pady=(5, 0))
    
    def create_input_form(self, parent):
        self.input_form = TaskInputForm(parent, self.add_task)
    
    def create_task_list(self, parent):
        list_frame = ttk.LabelFrame(parent, text="Lista zadań", padding="10")
        list_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S))
        list_frame.columnconfigure(0, weight=1)
        list_frame.rowconfigure(1, weight=1)
        
        toolbar_frame = ttk.Frame(list_frame)
        toolbar_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        
        self.create_toolbar(toolbar_frame)
        
        self.task_canvas = tk.Canvas(list_frame, bg='white')
        scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=self.task_canvas.yview)
        self.scrollable_frame = ttk.Frame(self.task_canvas)
        
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.task_canvas.configure(scrollregion=self.task_canvas.bbox("all"))
        )
        
        self.task_canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.task_canvas.configure(yscrollcommand=scrollbar.set)
        
        self.task_canvas.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=1, column=1, sticky=(tk.N, tk.S))
        
        self.scrollable_frame.columnconfigure(0, weight=1)
    
    def create_toolbar(self, parent):
        filter_frame = ttk.LabelFrame(parent, text="Filtruj zadania")
        filter_frame.pack(side=tk.LEFT, padx=(0, 10))
        
        self.filter_var = tk.StringVar(value="all")
        
        ttk.Radiobutton(filter_frame, text="Wszystkie", variable=self.filter_var, 
                       value="all", command=self.refresh_task_list).pack(side=tk.LEFT)
        ttk.Radiobutton(filter_frame, text="Do zrobienia", variable=self.filter_var, 
                       value="pending", command=self.refresh_task_list).pack(side=tk.LEFT)
        ttk.Radiobutton(filter_frame, text="Wykonane", variable=self.filter_var, 
                       value="completed", command=self.refresh_task_list).pack(side=tk.LEFT)
        
        actions_frame = ttk.Frame(parent)
        actions_frame.pack(side=tk.RIGHT)
        
        clear_btn = ttk.Button(actions_frame, text="🗑️ Wyczyść wykonane", 
                              command=self.clear_completed_tasks, style='Clear.TButton')
        clear_btn.pack(side=tk.RIGHT, padx=5)
        
        refresh_btn = ttk.Button(actions_frame, text="🔄 Odśwież", 
                                command=self.refresh_task_list)
        refresh_btn.pack(side=tk.RIGHT)
    
    def create_footer(self, parent):
        footer_frame = ttk.Frame(parent)
        footer_frame.grid(row=3, column=0, columnspan=3, pady=(20, 0))
        
        self.stats_display = StatsDisplay(footer_frame)
    
    def add_task(self, title: str, description: str):
        try:
            task = self.task_manager.add_task(title, description)
            self.refresh_task_list()
            messagebox.showinfo("Sukces", f"Zadanie '{task.title}' zostało dodane!")
        except ValueError as e:
            messagebox.showerror("Błąd", str(e))
    
    def toggle_task(self, task_id: int):
        if self.task_manager.toggle_task_completion(task_id):
            self.refresh_task_list()
        else:
            messagebox.showerror("Błąd", "Nie udało się zaktualizować zadania!")
    
    def edit_task(self, task_id: int):
        task = self.task_manager.get_task_by_id(task_id)
        if not task:
            messagebox.showerror("Błąd", "Zadanie nie zostało znalezione!")
            return
        
        new_title = simpledialog.askstring("Edytuj zadanie", 
                                          "Nowy tytuł:", 
                                          initialvalue=task.title)
        if new_title and new_title.strip():
            if self.task_manager.update_task(task_id, new_title.strip()):
                self.refresh_task_list()
                messagebox.showinfo("Sukces", "Zadanie zostało zaktualizowane!")
            else:
                messagebox.showerror("Błąd", "Nie udało się zaktualizować zadania!")
    
    def delete_task(self, task_id: int):
        task = self.task_manager.get_task_by_id(task_id)
        if not task:
            return
        
        if messagebox.askyesno("Potwierdzenie", 
                              f"Czy na pewno chcesz usunąć zadanie:\n'{task.title}'?"):
            if self.task_manager.delete_task(task_id):
                self.refresh_task_list()
                messagebox.showinfo("Sukces", "Zadanie zostało usunięte!")
            else:
                messagebox.showerror("Błąd", "Nie udało się usunąć zadania!")
    
    def clear_completed_tasks(self):
        completed_count = len(self.task_manager.get_completed_tasks())
        if completed_count == 0:
            messagebox.showinfo("Info", "Brak wykonanych zadań do usunięcia.")
            return
        
        if messagebox.askyesno("Potwierdzenie", 
                              f"Czy na pewno chcesz usunąć {completed_count} wykonanych zadań?"):
            cleared_count = self.task_manager.clear_completed_tasks()
            self.refresh_task_list()
            messagebox.showinfo("Sukces", f"Usunięto {cleared_count} wykonanych zadań!")
    
    def refresh_task_list(self):
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()
        
        filter_value = self.filter_var.get()
        
        if filter_value == "all":
            tasks = self.task_manager.get_tasks_sorted()
        elif filter_value == "pending":
            tasks = [t for t in self.task_manager.get_tasks_sorted() if not t.completed]
        elif filter_value == "completed":
            tasks = [t for t in self.task_manager.get_tasks_sorted() if t.completed]
        else:
            tasks = self.task_manager.get_tasks_sorted()
        
        if not tasks:
            empty_label = ttk.Label(self.scrollable_frame, 
                                  text="🗂️ Brak zadań do wyświetlenia.\nDodaj swoje pierwsze zadanie powyżej!",
                                  font=('Arial', 12),
                                  foreground='#7f8c8d',
                                  justify=tk.CENTER)
            empty_label.grid(row=0, column=0, pady=50)
        else:
            for i, task in enumerate(tasks):
                TaskWidget(self.scrollable_frame, task, i, 
                          self.toggle_task, self.edit_task, self.delete_task)
        
        self.update_stats()
    
    def update_stats(self):
        stats = self.task_manager.get_stats()
        self.stats_display.update_stats(stats)
    
    def on_closing(self):
        self.task_manager.save_tasks()
        self.root.destroy()
    
    def run(self):
        self.root.mainloop()