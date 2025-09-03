import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import json
import os
from datetime import datetime
from typing import List, Dict

class TodoApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("ToDoLista - Elegancki Manager Zadań")
        self.root.geometry("800x600")
        self.root.configure(bg='#f0f0f0')
        
        self.data_file = "tasks.json"
        self.tasks = self.load_tasks()
        
        self.setup_styles()
        self.create_widgets()
        self.refresh_task_list()
        
    def setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')
        
        style.configure('Title.TLabel', 
                       font=('Arial', 20, 'bold'),
                       background='#f0f0f0',
                       foreground='#2c3e50')
        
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
    
    def create_widgets(self):
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(2, weight=1)
        
        title_label = ttk.Label(main_frame, text="🗂️ Moja ToDoLista", style='Title.TLabel')
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 30))
        
        input_frame = ttk.LabelFrame(main_frame, text="Dodaj nowe zadanie", padding="15")
        input_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 20))
        input_frame.columnconfigure(1, weight=1)
        
        ttk.Label(input_frame, text="Tytuł:").grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        self.title_entry = ttk.Entry(input_frame, font=('Arial', 11))
        self.title_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=(0, 5))
        
        ttk.Label(input_frame, text="Opis:").grid(row=1, column=0, sticky=tk.W, pady=(5, 0))
        self.desc_text = tk.Text(input_frame, height=3, font=('Arial', 10))
        self.desc_text.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=(5, 10))
        
        add_button = ttk.Button(input_frame, text="➕ Dodaj zadanie", 
                               command=self.add_task, style='Add.TButton')
        add_button.grid(row=2, column=1, sticky=tk.E, pady=(10, 0))
        
        self.title_entry.bind('<Return>', lambda e: self.add_task())
        
        list_frame = ttk.LabelFrame(main_frame, text="Lista zadań", padding="10")
        list_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S))
        list_frame.columnconfigure(0, weight=1)
        list_frame.rowconfigure(0, weight=1)
        
        self.task_canvas = tk.Canvas(list_frame, bg='white')
        scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=self.task_canvas.yview)
        self.scrollable_frame = ttk.Frame(self.task_canvas)
        
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.task_canvas.configure(scrollregion=self.task_canvas.bbox("all"))
        )
        
        self.task_canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.task_canvas.configure(yscrollcommand=scrollbar.set)
        
        self.task_canvas.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        self.scrollable_frame.columnconfigure(0, weight=1)
        
        stats_frame = ttk.Frame(main_frame)
        stats_frame.grid(row=3, column=0, columnspan=3, pady=(20, 0))
        
        self.stats_label = ttk.Label(stats_frame, font=('Arial', 10))
        self.stats_label.pack()
    
    def load_tasks(self) -> List[Dict]:
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return []
        return []
    
    def save_tasks(self):
        try:
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump(self.tasks, f, ensure_ascii=False, indent=2)
        except Exception as e:
            messagebox.showerror("Błąd", f"Nie udało się zapisać zadań: {e}")
    
    def add_task(self):
        title = self.title_entry.get().strip()
        description = self.desc_text.get("1.0", tk.END).strip()
        
        if not title:
            messagebox.showwarning("Błąd", "Tytuł zadania nie może być pusty!")
            return
        
        task = {
            'id': len(self.tasks) + 1,
            'title': title,
            'description': description,
            'completed': False,
            'created_at': datetime.now().isoformat()
        }
        
        self.tasks.append(task)
        self.save_tasks()
        
        self.title_entry.delete(0, tk.END)
        self.desc_text.delete("1.0", tk.END)
        
        self.refresh_task_list()
        messagebox.showinfo("Sukces", "Zadanie zostało dodane!")
    
    def toggle_task(self, task_id: int):
        for task in self.tasks:
            if task['id'] == task_id:
                task['completed'] = not task['completed']
                task['updated_at'] = datetime.now().isoformat()
                break
        
        self.save_tasks()
        self.refresh_task_list()
    
    def delete_task(self, task_id: int):
        if messagebox.askyesno("Potwierdzenie", "Czy na pewno chcesz usunąć to zadanie?"):
            self.tasks = [task for task in self.tasks if task['id'] != task_id]
            self.save_tasks()
            self.refresh_task_list()
            messagebox.showinfo("Sukces", "Zadanie zostało usunięte!")
    
    def edit_task(self, task_id: int):
        task = next((t for t in self.tasks if t['id'] == task_id), None)
        if not task:
            return
            
        new_title = simpledialog.askstring("Edytuj zadanie", "Nowy tytuł:", initialvalue=task['title'])
        if new_title:
            task['title'] = new_title.strip()
            task['updated_at'] = datetime.now().isoformat()
            self.save_tasks()
            self.refresh_task_list()
    
    def refresh_task_list(self):
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()
        
        if not self.tasks:
            empty_label = ttk.Label(self.scrollable_frame, 
                                  text="🗂️ Brak zadań do wyświetlenia.\nDodaj swoje pierwsze zadanie powyżej!",
                                  font=('Arial', 12),
                                  foreground='#7f8c8d',
                                  justify=tk.CENTER)
            empty_label.grid(row=0, column=0, pady=50)
        else:
            for i, task in enumerate(reversed(self.tasks)):
                self.create_task_widget(task, i)
        
        self.update_stats()
    
    def create_task_widget(self, task: Dict, row: int):
        task_frame = ttk.Frame(self.scrollable_frame, style='Task.TFrame', padding="10")
        task_frame.grid(row=row, column=0, sticky=(tk.W, tk.E), pady=5, padx=5)
        task_frame.columnconfigure(1, weight=1)
        
        status_icon = "✅" if task['completed'] else "⭕"
        status_color = "#27ae60" if task['completed'] else "#e74c3c"
        
        status_label = ttk.Label(task_frame, text=status_icon, font=('Arial', 16))
        status_label.grid(row=0, column=0, rowspan=2, padx=(0, 10))
        
        title_text = task['title']
        if task['completed']:
            title_text = f"✓ {title_text}"
        
        title_label = ttk.Label(task_frame, 
                               text=title_text,
                               font=('Arial', 12, 'bold' if not task['completed'] else 'normal'),
                               foreground='#2c3e50' if not task['completed'] else '#7f8c8d')
        title_label.grid(row=0, column=1, sticky=(tk.W, tk.E), pady=(0, 2))
        
        if task.get('description'):
            desc_label = ttk.Label(task_frame,
                                  text=task['description'],
                                  font=('Arial', 10),
                                  foreground='#7f8c8d',
                                  wraplength=400)
            desc_label.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=(0, 5))
        
        created_date = datetime.fromisoformat(task['created_at']).strftime('%d.%m.%Y %H:%M')
        date_label = ttk.Label(task_frame,
                              text=f"Utworzone: {created_date}",
                              font=('Arial', 9),
                              foreground='#95a5a6')
        date_label.grid(row=2, column=1, sticky=tk.W)
        
        button_frame = ttk.Frame(task_frame)
        button_frame.grid(row=0, column=2, rowspan=3, padx=(10, 0))
        
        complete_btn_text = "Cofnij" if task['completed'] else "Wykonano"
        complete_btn = ttk.Button(button_frame,
                                 text=complete_btn_text,
                                 command=lambda: self.toggle_task(task['id']),
                                 style='Complete.TButton',
                                 width=8)
        complete_btn.pack(pady=2)
        
        edit_btn = ttk.Button(button_frame,
                             text="Edytuj",
                             command=lambda: self.edit_task(task['id']),
                             width=8)
        edit_btn.pack(pady=2)
        
        delete_btn = ttk.Button(button_frame,
                               text="Usuń",
                               command=lambda: self.delete_task(task['id']),
                               style='Delete.TButton',
                               width=8)
        delete_btn.pack(pady=2)
    
    def update_stats(self):
        total = len(self.tasks)
        completed = sum(1 for task in self.tasks if task['completed'])
        pending = total - completed
        
        stats_text = f"📊 Łącznie: {total} | ✅ Wykonane: {completed} | ⏳ Do zrobienia: {pending}"
        self.stats_label.config(text=stats_text)
    
    def run(self):
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.root.mainloop()
    
    def on_closing(self):
        self.save_tasks()
        self.root.destroy()

if __name__ == "__main__":
    app = TodoApp()
    app.run()