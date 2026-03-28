"""
Meu RPG Assistant - Sistema de Gerenciamento de RPG de Mesa
Versão: 1.0.0
Autor: Letícia Lima
"""

import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os

# Adiciona o diretório atual ao path para imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from gui import MainApplication
from utils import setup_directories, load_config, save_config

class RPGAssistant:
    """Classe principal do aplicativo"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.config = load_config()
        self.setup_window()
        self.app = MainApplication(self.root, self.config)
        
    def setup_window(self):
        """Configura a janela principal"""
        self.root.title("Meu RPG Assistant")
        self.root.geometry("1400x800")
        self.root.minsize(1200, 700)
        
        # Ícone da aplicação
        try:
            icon_path = os.path.join("assets", "icons", "rpg_icon.ico")
            if os.path.exists(icon_path):
                self.root.iconbitmap(icon_path)
        except:
            pass
        
        # Configura tema dark por padrão
        style = ttk.Style()
        available_themes = style.theme_names()
        if 'clam' in available_themes:
            style.theme_use('clam')
        
    def run(self):
        """Executa o aplicativo"""
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.root.mainloop()
        
    def on_closing(self):
        """Manipula o fechamento da janela"""
        if messagebox.askokcancel("Sair", "Deseja realmente sair?"):
            # Salva configurações
            save_config(self.config)
            self.root.destroy()
            sys.exit(0)

def main():
    """Função principal"""
    print("🚀 Iniciando Meu RPG Assistant...")
    
    # Configura diretórios
    setup_directories()
    
    # Inicia aplicativo
    app = RPGAssistant()
    app.run()

if __name__ == "__main__":
    main()