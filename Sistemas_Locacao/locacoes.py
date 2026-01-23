import tkinter as tk
from tkinter import ttk, messagebox
from database import DatabaseManager
from utils import BusinessLogic
from datetime import datetime

class LocacoesUI:
    def __init__(self, notebook, db: DatabaseManager):
        self.db = db
        self.notebook = notebook
        
        # Aba Nova Locação
        self.frame_nova = ttk.Frame(notebook)
        self.notebook.add(self.frame_nova, text="Nova Locação")
        self.setup_nova_locacao()
        
        # Aba Gestão/Contratos
        self.frame_gestao = ttk.Frame(notebook)
        self.notebook.add(self.frame_gestao, text="Gestão de Contratos")
        self.setup_gestao()

    # ================= NOVA LOCAÇÃO =================
    def setup_nova_locacao(self):
        # 1. Seleção do Cliente
        top_frame = ttk.LabelFrame(self.frame_nova, text="1. Selecionar Cliente")
        top_frame.pack(fill="x", padx=10, pady=5)
        
        self.combo_clientes = ttk.Combobox(top_frame, width=50)
        self.combo_clientes.pack(side="left", padx=5, pady=5)
        ttk.Button(top_frame, text="Atualizar Lista", command=self.carregar_combo_clientes).pack(side="left", padx=5)
        
        # 2. Configuração do Período
        mid_frame = ttk.LabelFrame(self.frame_nova, text="2. Período")
        mid_frame.pack(fill="x", padx=10, pady=5)
        
        ttk.Label(mid_frame, text="Data Início (dd/mm/aaaa):").pack(side="left", padx=5)
        self.entry_dt_ini = ttk.Entry(mid_frame, width=15)
        self.entry_dt_ini.pack(side="left", padx=5)
        self.entry_dt_ini.insert(0, datetime.now().strftime("%d/%m/%Y"))
        
        ttk.Label(mid_frame, text="Dias:").pack(side="left", padx=5)
        self.entry_dias = ttk.Entry(mid_frame, width=5)
        self.entry_dias.pack(side="left", padx=5)
        
        # 3. Adicionar Itens (Carrinho)
        cart_frame = ttk.LabelFrame(self.frame_nova, text="3. Adicionar Itens")
        cart_frame.pack(fill="both", expand=True, padx=10, pady=5)
        
        sel_frame = ttk.Frame(cart_frame)
        sel_frame.pack(fill="x", padx=5, pady=5)
        
        ttk.Label(sel_frame, text="Material:").pack(side="left")
        self.combo_materiais = ttk.Combobox(sel_frame, width=40)
        self.combo_materiais.pack(side="left", padx=5)
        
        ttk.Label(sel_frame, text="Qtd:").pack(side="left")
        self.entry_qtd_item = ttk.Entry(sel_frame, width=5)
        self.entry_qtd_item.pack(side="left", padx=5)
        
        ttk.Button(sel_frame, text="Adicionar ao Contrato", style="Action.TButton", command=self.add_item_carrinho).pack(side="left", padx=10)
        
        # Tabela do Carrinho
        cols = ("ID", "Material", "Qtd", "Unitário", "Total Item")
        self.tree_cart = ttk.Treeview(cart_frame, columns=cols, show="headings", height=5)
        for col in cols: self.tree_cart.heading(col, text=col)
        self.tree_cart.pack(fill="both", expand=True, padx=5, pady=5)
        
        # 4. Total e Fechamento
        bottom_frame = ttk.Frame(self.frame_nova)
        bottom_frame.pack(fill="x", padx=10, pady=10)
        
        self.lbl_total = ttk.Label(bottom_frame, text="Total Previsto: R$ 0,00", font=("Arial", 14, "bold"))
        self.lbl_total.pack(side="right", padx=20)
        
        ttk.Button(bottom_frame, text="FINALIZAR CONTRATO", style="Action.TButton", command=self.finalizar_contrato).pack(side="right")
        
        # Inicializa combos
        self.carregar_combo_clientes()
        self.carregar_combo_materiais()
        self.carrinho = [] # Lista de dicts

    def carregar_combo_clientes(self):
        clientes = self.db.get_clientes()
        # Lista formatada: "ID - Nome"
        vals = [f"{c[0]} - {c[1]}" for c in clientes]
        self.combo_clientes['values'] = vals

    def carregar_combo_materiais(self):
        mats = self.db.get_materiais()
        # Formato: "ID - Nome | R$ XX.XX"
        vals = [f"{m[0]} - {m[1]} | R$ {m[3]:.2f}" for m in mats if m[4] > 0] # Apenas com estoque
        self.combo_materiais['values'] = vals

    def add_item_carrinho(self):
        sel_mat = self.combo_materiais.get()
        qtd_str = self.entry_qtd_item.get()
        
        if not sel_mat or not qtd_str: return
        
        try:
            id_mat = int(sel_mat.split(" - ")[0])
            # Parse nome e valor
            resto = sel_mat.split(" - ")[1]
            nome_mat = resto.split(" | ")[0]
            val_unit = float(resto.split("R$ ")[1])
            qtd = int(qtd_str)
            
            # Checar estoque (busca no DB)
            mat_db = self.db.get_material_by_id(id_mat)
            if mat_db and mat_db[4] < qtd:
                messagebox.showerror("Estoque", f"Estoque insuficiente! Disponível: {mat_db[4]}")
                return
            
            dias_str = self.entry_dias.get()
            dias = int(dias_str) if dias_str else 1
            
            total_item = val_unit * qtd * dias
            
            # Add to list
            self.carrinho.append({
                "id": id_mat, "nome": nome_mat, "qtd": qtd, 
                "unit": val_unit, "total": total_item
            })
            
            self.atualizar_tabela_carrinho()
            
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao adicionar: {e}")

    def atualizar_tabela_carrinho(self):
        for i in self.tree_cart.get_children(): self.tree_cart.delete(i)
        
        dias = int(self.entry_dias.get()) if self.entry_dias.get() else 1
        total_geral = 0
        
        for item in self.carrinho:
            # Recalcula total caso dias tenha mudado
            item["total"] = item["unit"] * item["qtd"] * dias
            
            self.tree_cart.insert("", "end", values=(
                item["id"], item["nome"], item["qtd"], 
                BusinessLogic.formatar_moeda(item["unit"]), 
                BusinessLogic.formatar_moeda(item["total"])
            ))
            total_geral += item["total"]
            
        self.lbl_total.config(text=f"Total Previsto ({dias} dias): {BusinessLogic.formatar_moeda(total_geral)}")

    def finalizar_contrato(self):
        cli_sel = self.combo_clientes.get()
        dt_ini = self.entry_dt_ini.get()
        dias = self.entry_dias.get()
        
        if not cli_sel or not dt_ini or not dias:
            messagebox.showerror("Erro", "Preencha Cliente, Data e Dias.")
            return
            
        if not self.carrinho:
            messagebox.showerror("Erro", "Adicione itens ao carrinho.")
            return

        try:
            id_cli = int(cli_sel.split(" - ")[0])
            dias = int(dias)
            dt_ini_iso = BusinessLogic.converter_data_para_iso(dt_ini)
            if not dt_ini_iso: raise ValueError("Data inválida")
            
            dt_fim = BusinessLogic.calcular_vencimento(dt_ini_iso, dias)
            dt_fim_iso = dt_fim.strftime("%Y-%m-%d")
            
            total_previsto = sum(item["total"] for item in self.carrinho)
            
            # Preparar itens para DB: (id_mat, qtd, unit)
            itens_db = [(i["id"], i["qtd"], i["unit"]) for i in self.carrinho]
            
            ok, msg = self.db.criar_contrato(id_cli, dt_ini_iso, dt_fim_iso, total_previsto, itens_db)
            
            if ok:
                messagebox.showinfo("Sucesso", msg)
                self.carrinho = []
                self.atualizar_tabela_carrinho()
                self.entry_dias.delete(0, tk.END)
                self.carregar_gestao() # Atualiza outra aba
            else:
                messagebox.showerror("Erro", msg)
                
        except Exception as e:
            messagebox.showerror("Erro", f"Falha: {e}")

    # ================= GESTÃO =================
    def setup_gestao(self):
        # Filtros
        filter_frame = ttk.Frame(self.frame_gestao)
        filter_frame.pack(fill="x", padx=10, pady=5)
        ttk.Button(filter_frame, text="Atualizar Lista", command=self.carregar_gestao).pack(side="left")
        ttk.Button(filter_frame, text="Baixar / Devolver", style="Action.TButton", command=self.baixar_contrato).pack(side="left", padx=10)
        
        # Tabela Contratos Ativos
        cols = ("ID", "Cliente", "Início", "Prev. Fim", "Valor Previsto", "Status")
        self.tree_gestao = ttk.Treeview(self.frame_gestao, columns=cols, show="headings")
        for col in cols: self.tree_gestao.heading(col, text=col)
        
        self.tree_gestao.pack(fill="both", expand=True, padx=10, pady=5)
        
        # Tags de cor
        self.tree_gestao.tag_configure("VENCIDO", background="#ffcccc")
        self.tree_gestao.tag_configure("NO PRAZO", background="#ccffcc")
        self.tree_gestao.tag_configure("VENCE HOJE", background="#ffffcc")
        
        self.carregar_gestao()

    def carregar_gestao(self):
        for i in self.tree_gestao.get_children(): self.tree_gestao.delete(i)
        
        contratos = self.db.get_contratos_ativos()
        for row in contratos:
            # row: id, nome, dt_ini, dt_fim, val, status
            dt_fim_iso = row[3]
            status_real = BusinessLogic.status_contrato(dt_fim_iso)
            
            vals = list(row)
            vals[2] = BusinessLogic.converter_data_para_br(vals[2]) # Ini
            vals[3] = BusinessLogic.converter_data_para_br(vals[3]) # Fim
            vals[4] = BusinessLogic.formatar_moeda(vals[4])
            vals[5] = status_real # Atualiza status visual
            
            self.tree_gestao.insert("", "end", values=vals, tags=(status_real,))

    def baixar_contrato(self):
        sel = self.tree_gestao.focus()
        if not sel: return
        
        dados = self.tree_gestao.item(sel, "values")
        id_con = dados[0]
        
        # Pop-up simples para confirmar valor final
        win = tk.Toplevel()
        win.title(f"Baixa Contrato #{id_con}")
        win.geometry("300x200")
        
        ttk.Label(win, text="Data Devolução:").pack(pady=5)
        entry_dt = ttk.Entry(win)
        entry_dt.pack(pady=5)
        entry_dt.insert(0, datetime.now().strftime("%d/%m/%Y"))
        
        ttk.Label(win, text="Valor Final Pago (R$):").pack(pady=5)
        entry_val = ttk.Entry(win)
        entry_val.pack(pady=5)
        # Tenta prever valor baseado em dias reais?
        # Por simplicidade, sugere o valor previsto
        val_previsto_str = dados[4].replace("R$ ", "").replace(".", "").replace(",", ".")
        entry_val.insert(0, val_previsto_str)
        
        def confirmar():
            try:
                dt_iso = BusinessLogic.converter_data_para_iso(entry_dt.get())
                val = float(entry_val.get())
                
                ok, msg = self.db.finalizar_contrato(id_con, dt_iso, val)
                if ok:
                    messagebox.showinfo("Sucesso", msg)
                    win.destroy()
                    self.carregar_gestao()
                    self.carregar_combo_materiais() # Repõe estoque
                else:
                    messagebox.showerror("Erro", msg)
            except Exception as e:
                messagebox.showerror("Erro", f"Dados inválidos: {e}")
        
        ttk.Button(win, text="Confirmar Baixa", style="Action.TButton", command=confirmar).pack(pady=10)
