import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from typing import Callable, Optional

from models.task import Task


class TaskWidget:
    def __init__(self, parent: ttk.Frame, task: Task, row: int, 
                 on_toggle: Callable[[int], None],
                 on_edit: Callable[[int], None],
                 on_delete: Callable[[int], None]):
        self.parent = parent
        self.task = task
        self.row = row
        self.on_toggle = on_toggle
        self.on_edit = on_edit
        self.on_delete = on_delete
        
        self.create_widget()
    
    def create_widget(self):
        self.task_frame = ttk.Frame(self.parent, style='Task.TFrame', padding="10")
        self.task_frame.grid(row=self.row, column=0, sticky=(tk.W, tk.E), pady=5, padx=5)
        self.task_frame.columnconfigure(1, weight=1)
        
        status_icon = "✅" if self.task.completed else "⭕"
        
        status_label = ttk.Label(self.task_frame, text=status_icon, font=('Arial', 16))
        status_label.grid(row=0, column=0, rowspan=2, padx=(0, 10))
        
        title_text = self.task.title
        if self.task.completed:
            title_text = f"✓ {title_text}"
        
        title_label = ttk.Label(self.task_frame, 
                               text=title_text,
                               font=('Arial', 12, 'bold' if not self.task.completed else 'normal'),
                               foreground='#2c3e50' if not self.task.completed else '#7f8c8d')
        title_label.grid(row=0, column=1, sticky=(tk.W, tk.E), pady=(0, 2))
        
        if self.task.description:
            desc_label = ttk.Label(self.task_frame,
                                  text=self.task.description,
                                  font=('Arial', 10),
                                  foreground='#7f8c8d',
                                  wraplength=400)
            desc_label.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=(0, 5))
        
        if self.task.created_at:
            created_date = self.task.created_at.strftime('%d.%m.%Y %H:%M')
            date_label = ttk.Label(self.task_frame,
                                  text=f"Utworzone: {created_date}",
                                  font=('Arial', 9),
                                  foreground='#95a5a6')
            date_label.grid(row=2, column=1, sticky=tk.W)
        
        self.create_buttons()
    
    def create_buttons(self):
        button_frame = ttk.Frame(self.task_frame)
        button_frame.grid(row=0, column=2, rowspan=3, padx=(10, 0))
        
        complete_btn_text = "Cofnij" if self.task.completed else "Wykonano"
        complete_btn = ttk.Button(button_frame,
                                 text=complete_btn_text,
                                 command=lambda: self.on_toggle(self.task.id),
                                 style='Complete.TButton',
                                 width=8)
        complete_btn.pack(pady=2)
        
        edit_btn = ttk.Button(button_frame,
                             text="Edytuj",
                             command=lambda: self.on_edit(self.task.id),
                             style='Edit.TButton',
                             width=8)
        edit_btn.pack(pady=2)
        
        delete_btn = ttk.Button(button_frame,
                               text="Usuń",
                               command=lambda: self.on_delete(self.task.id),
                               style='Delete.TButton',
                               width=8)
        delete_btn.pack(pady=2)


class TaskInputForm:
    def __init__(self, parent: ttk.Frame, on_submit: Callable[[str, str], None]):
        self.parent = parent
        self.on_submit = on_submit
        
        self.create_form()
    
    def create_form(self):
        input_frame = ttk.LabelFrame(self.parent, text="Dodaj nowe zadanie", padding="15")
        input_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 20))
        input_frame.columnconfigure(1, weight=1)
        
        ttk.Label(input_frame, text="Tytuł:").grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        self.title_entry = ttk.Entry(input_frame, font=('Arial', 11))
        self.title_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=(0, 5))
        
        ttk.Label(input_frame, text="Opis:").grid(row=1, column=0, sticky=tk.W, pady=(5, 0))
        self.desc_text = tk.Text(input_frame, height=3, font=('Arial', 10))
        self.desc_text.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=(5, 10))
        
        add_button = ttk.Button(input_frame, text="➕ Dodaj zadanie", 
                               command=self.submit_task, style='Add.TButton')
        add_button.grid(row=2, column=1, sticky=tk.E, pady=(10, 0))
        
        self.title_entry.bind('<Return>', lambda e: self.submit_task())
    
    def submit_task(self):
        title = self.title_entry.get().strip()
        description = self.desc_text.get("1.0", tk.END).strip()
        
        if not title:
            messagebox.showwarning("Błąd", "Tytuł zadania nie może być pusty!")
            return
        
        self.on_submit(title, description)
        self.clear_form()
    
    def clear_form(self):
        self.title_entry.delete(0, tk.END)
        self.desc_text.delete("1.0", tk.END)


class StatsDisplay:
    def __init__(self, parent: ttk.Frame):
        self.parent = parent
        self.stats_label = ttk.Label(parent, font=('Arial', 10))
        self.stats_label.pack()
    
    def update_stats(self, stats: dict):
        total = stats.get('total', 0)
        completed = stats.get('completed', 0)
        pending = stats.get('pending', 0)
        completion_rate = stats.get('completion_rate', 0)
        
        stats_text = (f"📊 Łącznie: {total} | ✅ Wykonane: {completed} | "
                     f"⏳ Do zrobienia: {pending} | 📈 Postęp: {completion_rate:.1f}%")
        self.stats_label.config(text=stats_text)