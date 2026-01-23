
theme_colors = {
    "primary": "#FF7A00",    # Laranja (Fundo principal / Destaques)
    "secondary": "#000000",  # Preto (Textos / Detalhes)
    "tertiary": "#FFFFFF",   # Branco (Áreas de contraste / Fundo de inputs)
    "action": "#FFD100",     # Amarelo (Botões de ação)
    "action_text": "#000000",
    "danger": "#D32F2F",     # Vermelho para botões de excluir/cancelar
    "success": "#388E3C",    # Verde para confirmações
    "bg_app": "#F0F0F0"      # Um cinza muito claro para o fundo da janela (melhor contraste)
}

fonts = {
    "h1": ("Arial", 18, "bold"),
    "h2": ("Arial", 14, "bold"),
    "body": ("Arial", 11),
    "body_bold": ("Arial", 11, "bold"),
    "small": ("Arial", 9)
}

def apply_styles(style_obj):
    """Configura o objeto ttk.Style com o tema personalizado."""
    
    # Reset
    style_obj.theme_use('clam')
    
    # Cores base
    bg_color = theme_colors["tertiary"]
    primary_color = theme_colors["primary"]
    
    # --- Frame & Label ---
    style_obj.configure("TFrame", background=bg_color)
    style_obj.configure("TLabel", background=bg_color, foreground=theme_colors["secondary"], font=fonts["body"])
    
    # Estilo específico para Frames container (fundo laranja se necessário, ou branco padrão)
    style_obj.configure("Main.TFrame", background=bg_color)
    style_obj.configure("Header.TFrame", background=primary_color)
    style_obj.configure("Header.TLabel", background=primary_color, foreground=theme_colors["tertiary"], font=fonts["h1"])
    
    # --- Buttons ---
    # Botão de Ação (Amarelo)
    style_obj.configure("Action.TButton",
                        background=theme_colors["action"],
                        foreground=theme_colors["action_text"],
                        font=fonts["body_bold"],
                        borderwidth=1)
    style_obj.map("Action.TButton",
                  background=[('active', '#FFC107'), ('pressed', '#FFB300')])

    # Botão Primário (Laranja)
    style_obj.configure("Primary.TButton",
                        background=theme_colors["primary"],
                        foreground="white",
                        font=fonts["body_bold"])
    style_obj.map("Primary.TButton",
                  background=[('active', '#E65100')])
                  
    # Botão Perigo (Vermelho)
    style_obj.configure("Danger.TButton",
                        background=theme_colors["danger"],
                        foreground="white",
                        font=fonts["body_bold"])
    
    # --- Inputs (Entry/Combobox) ---
    style_obj.configure("TEntry", fieldbackground="white", foreground="black")
    style_obj.configure("TCombobox", fieldbackground="white", foreground="black")
    
    # --- Treeview ---
    style_obj.configure("Treeview", 
                        background="white",
                        foreground="black",
                        fieldbackground="white",
                        font=fonts["body"],
                        rowheight=25)
    style_obj.configure("Treeview.Heading", 
                        background=primary_color, 
                        foreground="white", 
                        font=fonts["body_bold"])
    style_obj.map("Treeview", 
                  background=[('selected', theme_colors["action"])], 
                  foreground=[('selected', 'black')])
    
    # --- Notebook (Abas) ---
    style_obj.configure("TNotebook", background=theme_colors["primary"])
    style_obj.configure("TNotebook.Tab", 
                        background="#E0E0E0", 
                        foreground="black", 
                        padding=[10, 5], 
                        font=fonts["body_bold"])
    style_obj.map("TNotebook.Tab", 
                  background=[('selected', theme_colors["tertiary"])],
                  foreground=[('selected', theme_colors["primary"])])

    # --- LabelFrame ---
    style_obj.configure("TLabelframe", background=bg_color, foreground=theme_colors["primary"])
    style_obj.configure("TLabelframe.Label", background=bg_color, foreground=theme_colors["primary"], font=fonts["body_bold"])
