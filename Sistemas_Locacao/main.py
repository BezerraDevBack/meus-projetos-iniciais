import tkinter as tk
from tkinter import ttk
from database import DatabaseManager
from styles import apply_styles
from cadastros import CadastrosUI
from locacoes import LocacoesUI

class MainApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema Integrado de Locação - Construção Civil")
        self.root.geometry("1200x800")
        
        # 1. Banco de Dados
        self.db = DatabaseManager()
        
        # 2. Estilos
        self.style = ttk.Style()
        apply_styles(self.style)
        self.root.configure(bg="#F0F0F0")
        
        # 3. Layout Principal
        self.criar_header()
        self.criar_conteudo()
        
    def criar_header(self):
        header = ttk.Frame(self.root, style="Header.TFrame", padding=10)
        header.pack(fill="x")
        
        lbl_title = ttk.Label(header, text="SISTEMA DE LOCAÇÃO", style="Header.TLabel")
        lbl_title.pack(side="left")
        
        lbl_sub = ttk.Label(header, text="Gestão de Materiais e Contratos", 
                            background="#FF7A00", foreground="white", font=("Arial", 10))
        lbl_sub.pack(side="left", padx=20, pady=(5,0))

    def criar_conteudo(self):
        # Notebook principal
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)
        
        # --- Módulos ---
        # 1. Locações (Fluxo principal)
        self.ui_locacoes = LocacoesUI(self.notebook, self.db)
        
        # 2. Cadastros (Apoio)
        self.ui_cadastros = CadastrosUI(self.notebook, self.db)
        
        # 3. Sobre (Simples)
        frame_sobre = ttk.Frame(self.notebook)
        self.notebook.add(frame_sobre, text="Sobre")
        ttk.Label(frame_sobre, text="Desenvolvido com Python + Tkinter + SQLite", font=("Arial", 14)).pack(pady=50)

if __name__ == "__main__":
    root = tk.Tk()
    app = MainApp(root)
    root.mainloop()
