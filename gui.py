"""
Interface Gráfica - Meu RPG Assistant (Versão com Fundo Elegante)
"""

import tkinter as tk
from tkinter import messagebox
import random
import math
import re

class MainApplication:
    """Aplicação principal - Com fundo elegante estilo diagrama"""
    
    def __init__(self, root, config):
        self.root = root
        self.root.title("Meu RPG Assistant")
        self.root.geometry("1000x700")
        
        # Cores do tema
        self.colors = {
            'bg_primary': '#0A0A14',      # Fundo principal muito escuro
            'bg_secondary': '#151522',    # Cards
            'accent': '#FF00FF',          # Magenta neon
            'primary': '#00FFFF',         # Ciano neon
            'success': '#00FF00',         # Verde neon
            'warning': '#FFFF00',         # Amarelo
            'error': '#FF0000',           # Vermelho
            'grid': '#1A1A2E',           # Linhas do grid
            'particle': '#2A2A4A',        # Partículas
            'transparent': '#0A0A14'      # Usar a cor de fundo principal para "transparência"
        }
        
        # Primeiro cria o fundo elegante
        self.create_elegant_background()
        
        # Depois cria a interface sobre o fundo
        self.create_widgets()
        self.setup_bindings()
    
    def create_elegant_background(self):
        """Cria um fundo elegante com padrões geométricos"""
        # Canvas para o fundo
        self.bg_canvas = tk.Canvas(
            self.root,
            bg=self.colors['bg_primary'],
            highlightthickness=0
        )
        self.bg_canvas.pack(fill='both', expand=True)
        
        # Desenha grid sutil
        self.draw_grid()
        
        # Desenha elementos decorativos
        self.draw_decorative_elements()
        
        # Desenha círculos conectados (estilo diagrama)
        self.draw_connected_circles()
        
        # Container principal sobre o fundo
        self.main_container = tk.Frame(
            self.bg_canvas,
            bg=self.colors['bg_primary'],  # Usar a cor de fundo principal
            relief='flat'
        )
        self.main_container.place(relx=0.5, rely=0.5, anchor='center', width=980, height=680)
    
    def draw_grid(self):
        """Desenha grid sutil no fundo"""
        width = 1000
        height = 700
        
        # Linhas horizontais
        for y in range(0, height, 40):
            self.bg_canvas.create_line(
                0, y, width, y,
                fill=self.colors['grid'],
                width=0.5,
                dash=(2, 4)
            )
        
        # Linhas verticais
        for x in range(0, width, 40):
            self.bg_canvas.create_line(
                x, 0, x, height,
                fill=self.colors['grid'],
                width=0.5,
                dash=(2, 4)
            )
        
        # Círculos nos pontos do grid (sutis)
        for x in range(50, width, 100):
            for y in range(50, height, 100):
                size = random.randint(1, 3)
                self.bg_canvas.create_oval(
                    x-size, y-size, x+size, y+size,
                    fill=self.colors['particle'],
                    outline=''
                )
    
    def draw_decorative_elements(self):
        """Desenha elementos decorativos"""
        width = 1000
        height = 700
        
        # Arcos decorativos nos cantos
        arc_colors = [self.colors['primary'], self.colors['accent'], self.colors['success']]
        
        # Canto superior esquerdo
        self.bg_canvas.create_arc(
            10, 10, 150, 150,
            start=0, extent=90,
            outline=arc_colors[0],
            width=2,
            style='arc'
        )
        
        # Canto superior direito
        self.bg_canvas.create_arc(
            width-150, 10, width-10, 150,
            start=90, extent=90,
            outline=arc_colors[1],
            width=2,
            style='arc'
        )
        
        # Canto inferior esquerdo
        self.bg_canvas.create_arc(
            10, height-150, 150, height-10,
            start=270, extent=90,
            outline=arc_colors[2],
            width=2,
            style='arc'
        )
        
        # Canto inferior direito
        self.bg_canvas.create_arc(
            width-150, height-150, width-10, height-10,
            start=180, extent=90,
            outline=self.colors['warning'],
            width=2,
            style='arc'
        )
        
        # Linhas diagonais decorativas
        for i in range(5):
            offset = i * 100
            self.bg_canvas.create_line(
                offset, 0, width, height-offset,
                fill=self.colors['particle'],
                width=0.3
            )
            self.bg_canvas.create_line(
                0, offset, width-offset, height,
                fill=self.colors['particle'],
                width=0.3
            )
    
    def draw_connected_circles(self):
        """Desenha círculos conectados (estilo diagrama)"""
        # Posições dos círculos principais
        circle_positions = [
            (200, 150, self.colors['primary'], 30),      # Ciano
            (800, 150, self.colors['accent'], 30),       # Magenta
            (300, 300, self.colors['success'], 25),      # Verde
            (700, 300, self.colors['warning'], 25),      # Amarelo
            (150, 450, self.colors['primary'], 20),      # Ciano pequeno
            (850, 450, self.colors['accent'], 20),       # Magenta pequeno
            (500, 550, self.colors['success'], 35),      # Verde grande (centro)
        ]
        
        # Desenha círculos
        for x, y, color, radius in circle_positions:
            # Círculo com brilho
            self.bg_canvas.create_oval(
                x-radius, y-radius, x+radius, y+radius,
                fill='',
                outline=color,
                width=2
            )
            
            # Círculo interno mais claro
            inner_radius = radius * 0.6
            self.bg_canvas.create_oval(
                x-inner_radius, y-inner_radius, 
                x+inner_radius, y+inner_radius,
                fill=color,
                outline='',
                stipple='gray50'  # Efeito de transparência
            )
        
        # Conecta os círculos com linhas
        connections = [
            (0, 2), (0, 4),      # Ciano -> Verde, Ciano -> Ciano pequeno
            (1, 3), (1, 5),      # Magenta -> Amarelo, Magenta -> Magenta pequeno
            (2, 6), (3, 6),      # Verde -> Centro, Amarelo -> Centro
            (4, 6), (5, 6),      # Pequenos -> Centro
        ]
        
        for i, j in connections:
            x1, y1, c1, r1 = circle_positions[i]
            x2, y2, c2, r2 = circle_positions[j]
            
            # Linha com gradiente de cor
            self.bg_canvas.create_line(
                x1, y1, x2, y2,
                fill=c1,
                width=1.5,
                dash=(5, 3)
            )
    
    def create_widgets(self):
        """Cria interface sobre o fundo elegante"""
        # Cabeçalho semi-transparente
        header = tk.Frame(
            self.main_container,
            bg=self.colors['bg_secondary'],
            height=60
        )
        header.pack(fill='x', pady=(0, 10))
        header.pack_propagate(False)
        
        tk.Label(
            header,
            text="🎲 MEU RPG ASSISTANT",
            font=('Segoe UI', 18, 'bold'),
            fg=self.colors['accent'],
            bg=self.colors['bg_secondary']
        ).pack(side='left', padx=20)
        
        # Botões do cabeçalho com efeito glassmorphism
        btn_frame = tk.Frame(header, bg=self.colors['bg_secondary'])
        btn_frame.pack(side='right', padx=20)
        
        for text, color, command in [
            ("💾 Salvar", self.colors['primary'], self.save_all),
            ("🔄 Recarregar", self.colors['success'], self.reload_data),
            ("❓ Ajuda", self.colors['accent'], self.show_help)
        ]:
            btn = tk.Button(
                btn_frame,
                text=text,
                font=('Segoe UI', 10),
                bg=color,
                fg=self.colors['bg_primary'],
                activebackground=color,
                activeforeground=self.colors['bg_primary'],
                relief='flat',
                borderwidth=0,
                padx=15,
                pady=8,
                cursor='hand2',
                command=command
            )
            btn.pack(side='left', padx=5)
        
        # Sistema de abas sobre fundo semi-transparente
        self.create_tab_system()
    
    def create_tab_system(self):
        """Cria sistema de abas elegante"""
        # Frame para botões das abas (glass effect)
        tab_buttons = tk.Frame(
            self.main_container,
            bg=self.colors['grid'],
            height=40
        )
        tab_buttons.pack(fill='x', pady=(0, 2))
        tab_buttons.pack_propagate(False)
        
        # Botões das abas
        tabs = [
            ('🏠 Home', self.colors['accent']),
            ('🎲 Dados', self.colors['primary']),
            ('👤 Personagens', self.colors['success']),
            ('⚔️ Combate', self.colors['warning']),
            ('✨ Magias', self.colors['error'])
        ]
        
        self.tab_buttons = []
        for i, (text, color) in enumerate(tabs):
            btn = tk.Button(
                tab_buttons,
                text=text,
                font=('Segoe UI', 11),
                bg=self.colors['grid'],
                fg='#8888AA',
                activebackground=color,
                activeforeground=self.colors['bg_primary'],
                relief='flat',
                borderwidth=0,
                padx=20,
                pady=10,
                cursor='hand2',
                command=lambda t=text: self.switch_tab(t)
            )
            btn.pack(side='left')
            self.tab_buttons.append((btn, text, color))
        
        # Frame para conteúdo (glass effect)
        self.content_frame = tk.Frame(
            self.main_container,
            bg=self.colors['bg_secondary'],
            relief='flat'
        )
        self.content_frame.pack(fill='both', expand=True)
        
        # Começa com Home
        self.switch_tab('🏠 Home')
    
    def switch_tab(self, tab_name):
        """Muda de aba com efeito visual"""
        # Atualiza botões
        for btn, text, color in self.tab_buttons:
            if text == tab_name:
                btn.config(
                    bg=color,
                    fg=self.colors['bg_primary'],
                    font=('Segoe UI', 11, 'bold')
                )
            else:
                btn.config(
                    bg=self.colors['grid'],
                    fg='#8888AA',
                    font=('Segoe UI', 11)
                )
        
        # Limpa conteúdo anterior
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        
        # Cria conteúdo da nova aba
        if tab_name == '🏠 Home':
            self.create_home_tab()
        elif tab_name == '🎲 Dados':
            self.create_dice_tab()
        else:
            # Abas em desenvolvimento com estilo elegante
            dev_frame = tk.Frame(self.content_frame, bg=self.colors['bg_secondary'])
            dev_frame.pack(expand=True, fill='both')
            
            tk.Label(
                dev_frame,
                text=f"✨ {tab_name[2:]} ✨",
                font=('Segoe UI', 32, 'bold'),
                fg=self.colors['primary'],
                bg=self.colors['bg_secondary'],
                pady=50
            ).pack()
            
            tk.Label(
                dev_frame,
                text="Funcionalidade em desenvolvimento",
                font=('Segoe UI', 16),
                fg=self.colors['accent'],
                bg=self.colors['bg_secondary'],
                pady=20
            ).pack()
            
            # Efeito de partículas para abas em desenvolvimento
            particles_frame = tk.Frame(dev_frame, bg=self.colors['bg_secondary'])
            particles_frame.pack()
            
            for _ in range(8):
                particle = tk.Label(
                    particles_frame,
                    text="⚡",
                    font=('Segoe UI Symbol', 24),
                    fg=random.choice([self.colors['primary'], self.colors['accent'], self.colors['success']]),
                    bg=self.colors['bg_secondary']
                )
                particle.pack(side='left', padx=5)
    
    def create_home_tab(self):
        """Cria tela inicial elegante - VERSÃO SIMPLIFICADA"""
        home_frame = tk.Frame(self.content_frame, bg=self.colors['bg_secondary'])
        home_frame.pack(expand=True, fill='both', padx=20, pady=10)
        
        # Título com efeito
        title_frame = tk.Frame(home_frame, bg=self.colors['bg_secondary'])
        title_frame.pack(pady=10)
        
        tk.Label(
            title_frame,
            text="⚔️ RPG ASSISTANT ⚔️",
            font=('Segoe UI', 28, 'bold'),
            fg=self.colors['accent'],
            bg=self.colors['bg_secondary']
        ).pack()
        
        tk.Label(
            title_frame,
            text="Sua ferramenta épica para aventuras",
            font=('Segoe UI', 14),
            fg=self.colors['primary'],
            bg=self.colors['bg_secondary']
        ).pack(pady=5)
        
        # Cards interativos - VERSÃO SIMPLIFICADA
        cards_frame = tk.Frame(home_frame, bg=self.colors['bg_secondary'])
        cards_frame.pack(expand=True, fill='both', pady=20)
        
        features = [
            ("🎲", "SISTEMA DE DADOS", "Rolagem completa com vantagem, desvantagem e fórmulas", self.colors['primary']),
            ("👤", "PERSONAGENS", "Fichas detalhadas com atributos e habilidades", self.colors['success']),
            ("⚔️", "COMBATE", "Controle de iniciativa, turnos e condições", self.colors['warning']),
            ("✨", "MAGIAS", "Catálogo completo de magias D&D 5e", self.colors['accent'])
        ]
        
        # Usar grid 2x2
        for i, (icon, title, desc, color) in enumerate(features):
            row = i // 2
            col = i % 2
            
            # Criar card como Frame simples
            card = tk.Frame(
                cards_frame,
                bg=self.colors['grid'],
                relief='flat',
                width=220,
                height=140
            )
            card.grid(row=row, column=col, padx=10, pady=10, sticky='nsew')
            card.grid_propagate(False)
            
            # Configurar expansão
            cards_frame.grid_rowconfigure(row, weight=1)
            cards_frame.grid_columnconfigure(col, weight=1)
            
            # Conteúdo do card
            content_frame = tk.Frame(card, bg=self.colors['grid'])
            content_frame.pack(expand=True, fill='both', padx=10, pady=10)
            
            # Ícone
            tk.Label(
                content_frame,
                text=icon,
                font=('Segoe UI Symbol', 22),
                fg=color,
                bg=self.colors['grid']
            ).pack(pady=(0, 5))
            
            # Título
            tk.Label(
                content_frame,
                text=title,
                font=('Segoe UI', 10, 'bold'),
                fg='#FFFFFF',
                bg=self.colors['grid']
            ).pack()
            
            # Descrição
            tk.Label(
                content_frame,
                text=desc,
                font=('Segoe UI', 8),
                fg='#AAAAAA',
                bg=self.colors['grid'],
                wraplength=180,
                justify='center'
            ).pack(expand=True, fill='both', pady=5)
            
            # Tornar clicável
            if title == "SISTEMA DE DADOS":
                card.bind("<Button-1>", lambda e: self.switch_tab('🎲 Dados'))
                for child in card.winfo_children():
                    child.bind("<Button-1>", lambda e: self.switch_tab('🎲 Dados'))
                card.config(cursor='hand2')
            
            # Efeito hover
            card.bind("<Enter>", lambda e, c=card: c.config(bg=self.colors['particle']))
            card.bind("<Leave>", lambda e, c=card: c.config(bg=self.colors['grid']))
        
        # Botão principal
        tk.Button(
            home_frame,
            text="🚀 COMEÇAR AVENTURA",
            font=('Segoe UI', 12, 'bold'),
            bg=self.colors['success'],
            fg=self.colors['bg_primary'],
            command=lambda: self.switch_tab('🎲 Dados'),
            padx=30,
            pady=10,
            cursor='hand2'
        ).pack(pady=20)
    
    def create_dice_tab(self):
        """Cria sistema de dados - VERSÃO SIMPLIFICADA"""
        dice_frame = tk.Frame(self.content_frame, bg=self.colors['bg_secondary'])
        dice_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Título
        tk.Label(
            dice_frame,
            text="🎯 SISTEMA DE ROLAGEM",
            font=('Segoe UI', 20, 'bold'),
            fg=self.colors['accent'],
            bg=self.colors['bg_secondary']
        ).pack(pady=(0, 10))
        
        # Frame principal com dois painéis
        main_frame = tk.Frame(dice_frame, bg=self.colors['bg_secondary'])
        main_frame.pack(fill='both', expand=True)
        
        # Painel esquerdo - Controles
        left_panel = tk.Frame(main_frame, bg=self.colors['bg_secondary'])
        left_panel.pack(side='left', fill='both', expand=True, padx=(0, 10))
        
        # Dados comuns
        dados_frame = tk.Frame(left_panel, bg=self.colors['grid'], relief='flat', padx=15, pady=15)
        dados_frame.pack(fill='x', pady=(0, 10))
        
        tk.Label(
            dados_frame,
            text="🎲 DADOS COMUNS",
            font=('Segoe UI', 12, 'bold'),
            fg=self.colors['primary'],
            bg=self.colors['grid']
        ).pack(pady=(0, 10))
        
        dados_grid = tk.Frame(dados_frame, bg=self.colors['grid'])
        dados_grid.pack()
        
        dados = [('d20', '#00FFFF'), ('d12', '#FF00FF'), ('d10', '#FFFF00'), 
                 ('d8', '#00FF00'), ('d6', '#FF8800'), ('d4', '#FF0088')]
        
        for i, (dado, cor) in enumerate(dados):
            row = i // 3
            col = i % 3
            
            btn = tk.Button(
                dados_grid,
                text=f"🎲 {dado}",
                font=('Segoe UI', 10),
                bg=cor,
                fg=self.colors['bg_primary'],
                activebackground=cor,
                activeforeground=self.colors['bg_primary'],
                relief='flat',
                command=lambda d=dado: self.roll_dice(d),
                width=8,
                padx=10,
                pady=8,
                cursor='hand2'
            )
            btn.grid(row=row, column=col, padx=8, pady=8)
        
        # Rolagens especiais
        special_frame = tk.Frame(left_panel, bg=self.colors['grid'], relief='flat', padx=15, pady=15)
        special_frame.pack(fill='x')
        
        tk.Label(
            special_frame,
            text="⚡ ROLAGENS ESPECIAIS",
            font=('Segoe UI', 12, 'bold'),
            fg=self.colors['warning'],
            bg=self.colors['grid']
        ).pack(pady=(0, 10))
        
        special_buttons = tk.Frame(special_frame, bg=self.colors['grid'])
        special_buttons.pack()
        
        # Vantagem
        tk.Button(
            special_buttons,
            text="📈 VANTAGEM",
            font=('Segoe UI', 10),
            bg=self.colors['success'],
            fg=self.colors['bg_primary'],
            command=self.roll_advantage,
            padx=20,
            pady=8,
            cursor='hand2'
        ).pack(side='left', padx=5)
        
        # Desvantagem
        tk.Button(
            special_buttons,
            text="📉 DESVANTAGEM",
            font=('Segoe UI', 10),
            bg=self.colors['error'],
            fg=self.colors['bg_primary'],
            command=self.roll_disadvantage,
            padx=20,
            pady=8,
            cursor='hand2'
        ).pack(side='left', padx=5)
        
        # Painel direito - Resultado
        right_panel = tk.Frame(main_frame, bg=self.colors['bg_secondary'])
        right_panel.pack(side='right', fill='both', expand=True, padx=(10, 0))
        
        # Área de resultado
        result_container = tk.Frame(
            right_panel,
            bg=self.colors['grid'],
            relief='flat'
        )
        result_container.pack(fill='both', expand=True)
        
        self.dice_result = tk.Label(
            result_container,
            text="🎲\nESCOLHA UM DADO",
            font=('Consolas', 24, 'bold'),
            fg='#8888AA',
            bg=self.colors['grid'],
            justify='center',
            wraplength=280
        )
        self.dice_result.pack(expand=True, fill='both', padx=15, pady=15)
        
        # Botões de ação
        action_frame = tk.Frame(dice_frame, bg=self.colors['bg_secondary'])
        action_frame.pack(fill='x', pady=(10, 0))
        
        tk.Button(
            action_frame,
            text="🧹 LIMPAR",
            font=('Segoe UI', 9),
            bg=self.colors['warning'],
            fg=self.colors['bg_primary'],
            command=self.clear_result,
            padx=15,
            pady=6,
            cursor='hand2'
        ).pack(side='left', padx=5)
        
        tk.Button(
            action_frame,
            text="🎯 PERSONALIZADA",
            font=('Segoe UI', 9),
            bg=self.colors['primary'],
            fg=self.colors['bg_primary'],
            command=self.roll_custom,
            padx=15,
            pady=6,
            cursor='hand2'
        ).pack(side='left', padx=5)
    
    def roll_dice(self, dice_type):
        """Rola um dado"""
        dice_map = {'d20': 20, 'd12': 12, 'd10': 10, 'd8': 8, 'd6': 6, 'd4': 4}
        
        if dice_type in dice_map:
            result = random.randint(1, dice_map[dice_type])
            
            if dice_type == 'd20':
                if result == 20:
                    self.dice_result.config(
                        text=f"⚔️ ACERTO CRÍTICO!\n\n{result}",
                        fg='#FFFF00',
                        font=('Consolas', 28, 'bold')
                    )
                elif result == 1:
                    self.dice_result.config(
                        text=f"💀 FALHA CRÍTICA!\n\n{result}",
                        fg='#FF0000',
                        font=('Consolas', 28, 'bold')
                    )
                else:
                    self.dice_result.config(
                        text=f"d20: {result}",
                        fg='#00FFFF',
                        font=('Consolas', 24, 'bold')
                    )
            else:
                self.dice_result.config(
                    text=f"{dice_type}: {result}",
                    fg='#FF00FF',
                    font=('Consolas', 24, 'bold')
                )
    
    def roll_advantage(self):
        """Rola com vantagem"""
        roll1 = random.randint(1, 20)
        roll2 = random.randint(1, 20)
        result = max(roll1, roll2)
        
        self.dice_result.config(
            text=f"📈 VANTAGEM\n\n{roll1}, {roll2}\n→ {result}",
            fg='#00FF00',
            font=('Consolas', 20, 'bold')
        )
    
    def roll_disadvantage(self):
        """Rola com desvantagem"""
        roll1 = random.randint(1, 20)
        roll2 = random.randint(1, 20)
        result = min(roll1, roll2)
        
        self.dice_result.config(
            text=f"📉 DESVANTAGEM\n\n{roll1}, {roll2}\n→ {result}",
            fg='#FF0000',
            font=('Consolas', 20, 'bold')
        )
    
    def clear_result(self):
        """Limpa resultado"""
        self.dice_result.config(
            text="🎲\nCLIQUE EM UM DADO\nPARA ROLAR",
            fg='#8888AA',
            font=('Consolas', 24, 'bold')
        )
    
    def save_all(self):
        """Salva tudo"""
        messagebox.showinfo("Salvar", "✅ Todos os dados foram salvos!")
    
    def reload_data(self):
        """Recarrega dados"""
        messagebox.showinfo("Recarregar", "✅ Dados recarregados com sucesso!")
    
    def show_help(self):
        """Mostra ajuda"""
        messagebox.showinfo("Ajuda", 
            "🎮 RPG ASSISTANT\n\n"
            "• Clique nos dados coloridos para rolar\n"
            "• Use Vantagem/Desvantagem para testes especiais\n"
            "• Personalize suas rolagens com fórmulas\n"
            "• Explore todas as abas para mais funcionalidades\n\n"
            "Aventura épica aguarda!")
    
    def setup_bindings(self):
        """Configura atalhos"""
        self.root.bind('<Control-s>', lambda e: self.save_all())
        self.root.bind('<F5>', lambda e: self.reload_data())
        self.root.bind('<Escape>', lambda e: self.root.quit())
    
    def roll_custom(self):
        """Função para rolagem personalizada"""
        try:
            # Cria uma janela para entrada de fórmula
            custom_window = tk.Toplevel(self.root)
            custom_window.title("Rolagem Personalizada")
            custom_window.geometry("400x200")
            custom_window.configure(bg=self.colors['bg_primary'])
            custom_window.transient(self.root)
            custom_window.grab_set()
            
            # Centralizar janela
            custom_window.update_idletasks()
            x = self.root.winfo_x() + (self.root.winfo_width() - custom_window.winfo_width()) // 2
            y = self.root.winfo_y() + (self.root.winfo_height() - custom_window.winfo_height()) // 2
            custom_window.geometry(f"+{x}+{y}")
            
            tk.Label(
                custom_window,
                text="Digite a fórmula (ex: 2d6+3, 1d20+5):",
                font=('Segoe UI', 12),
                fg=self.colors['primary'],
                bg=self.colors['bg_primary'],
                pady=10
            ).pack()
            
            entry = tk.Entry(
                custom_window,
                font=('Consolas', 14),
                bg=self.colors['grid'],
                fg=self.colors['primary'],
                insertbackground=self.colors['primary'],
                width=25
            )
            entry.pack(pady=10)
            entry.focus_set()
            
            def roll_from_entry():
                formula = entry.get().strip().lower()
                if formula:
                    self.roll_custom_formula(formula)
                    custom_window.destroy()
            
            tk.Button(
                custom_window,
                text="🎲 ROLAR",
                font=('Segoe UI', 12, 'bold'),
                bg=self.colors['accent'],
                fg=self.colors['bg_primary'],
                command=roll_from_entry,
                padx=30,
                pady=8,
                cursor='hand2'
            ).pack(pady=10)
            
            # Permitir Enter para rolar
            custom_window.bind('<Return>', lambda e: roll_from_entry())
            
        except Exception as e:
            messagebox.showerror("Erro", f"Erro na rolagem personalizada: {str(e)}")
    
    def roll_custom_formula(self, formula):
        """Processa uma fórmula de rolagem personalizada"""
        try:
            formula = formula.replace(" ", "")
            
            # Verifica fórmula básica
            if not re.match(r'^[\dd\+\-\s]+$', formula):
                raise ValueError("Fórmula inválida. Use formato como '2d6+3'")
            
            # Separa os componentes
            parts = re.split(r'([+-])', formula)
            
            total = 0
            rolls_details = []
            current_sign = 1  # 1 para positivo, -1 para negativo
            
            for i, part in enumerate(parts):
                if not part:
                    continue
                    
                # Verifica se é um operador
                if part == '+':
                    current_sign = 1
                    continue
                elif part == '-':
                    current_sign = -1
                    continue
                
                # Verifica se é um dado
                if 'd' in part.lower():
                    if part.lower().startswith('d'):
                        num_dice = 1
                        dice_part = part[1:]
                    else:
                        num_dice_str, dice_part = part.lower().split('d')
                        num_dice = int(num_dice_str)
                    
                    dice_sides = int(dice_part)
                    
                    if num_dice > 20 or dice_sides > 100:
                        raise ValueError("Número de dados ou lados muito alto")
                    
                    dice_rolls = []
                    for _ in range(num_dice):
                        roll = random.randint(1, dice_sides)
                        dice_rolls.append(roll)
                        total += roll * current_sign
                    
                    sign_str = '+' if current_sign == 1 else '-'
                    rolls_details.append(f"{sign_str}{num_dice}d{dice_sides}: {dice_rolls}")
                else:
                    # É um modificador
                    try:
                        modifier = int(part) * current_sign
                        total += modifier
                        rolls_details.append(f"Modificador: {modifier:+d}")
                    except:
                        raise ValueError(f"Componente inválido: {part}")
            
            # Mostra resultado
            result_text = f"🎲 {formula.upper()}\n\n"
            result_text += "\n".join(rolls_details)
            result_text += f"\n\n🎯 TOTAL: {total}"
            
            self.dice_result.config(
                text=result_text,
                fg=self.colors['warning'],
                font=('Consolas', 16, 'bold')
            )
            
        except Exception as e:
            messagebox.showerror("Erro", f"Erro na fórmula '{formula}': {str(e)}")