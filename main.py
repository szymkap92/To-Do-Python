#!/usr/bin/env python3
"""
Professional ToDoList Application
Elegancka aplikacja do zarządzania zadaniami z GUI w Tkinter

Autor: Claude Assistant
Data: 2025-09-03
"""

import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from gui.main_window import TodoGUI


def main():
    """Główna funkcja uruchamiająca aplikację"""
    try:
        app = TodoGUI()
        app.run()
    except KeyboardInterrupt:
        print("\nAplikacja została zamknięta przez użytkownika.")
    except Exception as e:
        print(f"Wystąpił nieoczekiwany błąd: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()