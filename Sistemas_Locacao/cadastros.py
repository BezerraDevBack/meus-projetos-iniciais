import tkinter as tk
from tkinter import ttk, messagebox
from database import DatabaseManager

class CadastrosUI:
    def __init__(self, notebook, db: DatabaseManager):
        self.db = db
        self.notebook = notebook
        
        # Aba Clientes
        self.frame_clientes = ttk.Frame(notebook)
        self.notebook.add(self.frame_clientes, text="Clientes")
        self.setup_clientes()
        
        # Aba Materiais
        self.frame_materiais = ttk.Frame(notebook)
        self.notebook.add(self.frame_materiais, text="Ferramentas/Materiais")
        self.setup_materiais()

    # ==================== CLIENTES ====================
    def setup_clientes(self):
        # Formulário
        form_frame = ttk.LabelFrame(self.frame_clientes, text="Cadastro de Cliente")
        form_frame.pack(fill="x", padx=10, pady=5)
        
        campos = ["Nome Completo", "CPF/CNPJ", "Endereço", "Telefone", "Email"]
        self.entries_cli = {}
        
        for i, campo in enumerate(campos):
            ttk.Label(form_frame, text=campo + ":").grid(row=0, column=i, padx=5, sticky="w")
            entry = ttk.Entry(form_frame)
            entry.grid(row=1, column=i, padx=5, sticky="ew")
            self.entries_cli[campo] = entry
            
        btn_frame = ttk.Frame(self.frame_clientes)
        btn_frame.pack(fill="x", padx=10, pady=5)
        
        ttk.Button(btn_frame, text="Salvar Cliente", style="Action.TButton", command=self.salvar_cliente).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Limpar", command=self.limpar_cliente).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Excluir Selecionado", style="Danger.TButton", command=self.excluir_cliente).pack(side="right", padx=5)
        
        # Tabela
        cols = ("ID", "Nome", "CPF/CNPJ", "Endereço", "Telefone", "Email")
        self.tree_cli = ttk.Treeview(self.frame_clientes, columns=cols, show="headings")
        for col in cols: self.tree_cli.heading(col, text=col)
        
        self.tree_cli.pack(fill="both", expand=True, padx=10, pady=5)
        self.tree_cli.bind("<<TreeviewSelect>>", self.select_cliente)
        
        self.carregar_clientes()

    def carregar_clientes(self):
        for i in self.tree_cli.get_children(): self.tree_cli.delete(i)
        for row in self.db.get_clientes():
            self.tree_cli.insert("", "end", values=row)

    def salvar_cliente(self):
        vals = [self.entries_cli[k].get() for k in ["Nome Completo", "CPF/CNPJ", "Endereço", "Telefone", "Email"]]
        if not vals[0] or not vals[1]:
            messagebox.showerror("Erro", "Nome e CPF/CNPJ são obrigatórios!")
            return
            
        # Verifica se é update (tem ID selecionado e CPF bate?) - Simplificado para Insert/Update base na seleção
        sel = self.tree_cli.focus()
        if sel:
            id_cli = self.tree_cli.item(sel, "values")[0]
            ok, msg = self.db.update_cliente(id_cli, tuple(vals))
        else:
            ok, msg = self.db.add_cliente(tuple(vals))
            
        if ok:
            messagebox.showinfo("Sucesso", msg)
            self.limpar_cliente()
            self.carregar_clientes()
        else:
            messagebox.showerror("Erro", msg)

    def select_cliente(self, event):
        sel = self.tree_cli.focus()
        if not sel: return
        vals = self.tree_cli.item(sel, "values")
        # vals: id, nome, cpf, end, tel, email
        keys = ["Nome Completo", "CPF/CNPJ", "Endereço", "Telefone", "Email"]
        for i, k in enumerate(keys):
            self.entries_cli[k].delete(0, tk.END)
            self.entries_cli[k].insert(0, vals[i+1])

    def limpar_cliente(self):
        for e in self.entries_cli.values(): e.delete(0, tk.END)
        self.tree_cli.selection_remove(self.tree_cli.selection())

    def excluir_cliente(self):
        sel = self.tree_cli.focus()
        if not sel: return
        id_cli = self.tree_cli.item(sel, "values")[0]
        if messagebox.askyesno("Confirmar", "Deseja excluir este cliente?"):
            self.db.delete_cliente(id_cli)
            self.carregar_clientes()
            self.limpar_cliente()

    # ==================== MATERIAIS ====================
    def setup_materiais(self):
        form_frame = ttk.LabelFrame(self.frame_materiais, text="Cadastro de Material")
        form_frame.pack(fill="x", padx=10, pady=5)
        
        self.entries_mat = {}
        campos = [("Nome do Material", 30), ("Descrição", 40), ("Valor Diário (R$)", 10), ("Estoque", 10)]
        
        for i, (label, width) in enumerate(campos):
            ttk.Label(form_frame, text=label+":").grid(row=0, column=i, padx=5, sticky="w")
            entry = ttk.Entry(form_frame, width=width)
            entry.grid(row=1, column=i, padx=5, sticky="w")
            self.entries_mat[label] = entry
            
        btn_frame = ttk.Frame(self.frame_materiais)
        btn_frame.pack(fill="x", padx=10, pady=5)
        
        ttk.Button(btn_frame, text="Salvar Material", style="Action.TButton", command=self.salvar_material).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Limpar", command=self.limpar_material).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Excluir Selecionado", style="Danger.TButton", command=self.excluir_material).pack(side="right", padx=5)
        
        cols = ("ID", "Nome", "Descrição", "Valor Diário", "Estoque")
        self.tree_mat = ttk.Treeview(self.frame_materiais, columns=cols, show="headings")
        for col in cols: self.tree_mat.heading(col, text=col)
        self.tree_mat.pack(fill="both", expand=True, padx=10, pady=5)
        self.tree_mat.bind("<<TreeviewSelect>>", self.select_material)
        
        self.carregar_materiais()

    def carregar_materiais(self):
        for i in self.tree_mat.get_children(): self.tree_mat.delete(i)
        for row in self.db.get_materiais():
            self.tree_mat.insert("", "end", values=row)

    def salvar_material(self):
        nome = self.entries_mat["Nome do Material"].get()
        desc = self.entries_mat["Descrição"].get()
        val = self.entries_mat["Valor Diário (R$)"].get()
        qtd = self.entries_mat["Estoque"].get()
        
        if not nome or not val:
            messagebox.showerror("Erro", "Nome e Valor são obrigatórios.")
            return
            
        try:
            val = float(val.replace(",", "."))
            qtd = int(qtd)
        except:
            messagebox.showerror("Erro", "Valor e Estoque devem ser numéricos.")
            return

        sel = self.tree_mat.focus()
        if sel:
            id_mat = self.tree_mat.item(sel, "values")[0]
            ok, msg = self.db.update_material(id_mat, (nome, desc, val, qtd))
        else:
            ok, msg = self.db.add_material((nome, desc, val, qtd))
            
        if ok:
            messagebox.showinfo("Sucesso", msg)
            self.limpar_material()
            self.carregar_materiais()
        else:
            messagebox.showerror("Erro", msg)

    def select_material(self, event):
        sel = self.tree_mat.focus()
        if not sel: return
        vals = self.tree_mat.item(sel, "values")
        self.entries_mat["Nome do Material"].delete(0, tk.END); self.entries_mat["Nome do Material"].insert(0, vals[1])
        self.entries_mat["Descrição"].delete(0, tk.END); self.entries_mat["Descrição"].insert(0, vals[2])
        self.entries_mat["Valor Diário (R$)"].delete(0, tk.END); self.entries_mat["Valor Diário (R$)"].insert(0, vals[3])
        self.entries_mat["Estoque"].delete(0, tk.END); self.entries_mat["Estoque"].insert(0, vals[4])

    def limpar_material(self):
        for e in self.entries_mat.values(): e.delete(0, tk.END)
        self.tree_mat.selection_remove(self.tree_mat.selection())

    def excluir_material(self):
        sel = self.tree_mat.focus()
        if not sel: return
        id_mat = self.tree_mat.item(sel, "values")[0]
        if messagebox.askyesno("Confirmar", "Deseja excluir este material?"):
            self.db.delete_material(id_mat)
            self.carregar_materiais()
            self.limpar_material()