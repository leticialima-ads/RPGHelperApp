"""
Interface Gráfica - Meu RPG Assistant (Versão Épica)
Interface estilo diagrama com tema dark elegante
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import json
import os
import random
import re
from typing import Dict, Any, Optional, Callable

from utils import load_config, save_config, logger

# ============================================================================
# CLASSE RPGDiagramHome - TELA INICIAL ÉPICA
# ============================================================================

class RPGDiagramHome:
    """Tela inicial em estilo diagrama épico para RPG"""
    
    def __init__(self, parent_frame, theme, switch_tab_callback):
        self.parent = parent_frame
        self.theme = theme
        self.switch_tab = switch_tab_callback
        
        self.colors = {
            'bg_primary': theme.colors['bg_primary'],
            'box_bg': theme.colors['bg_secondary'],
            'neon_cyan': theme.colors['primary'],      # Dados
            'neon_magenta': theme.colors['accent'],    # Magias
            'neon_green': theme.colors['success'],     # Personagens
            'neon_yellow': theme.colors['warning'],    # Combate
            'neon_orange': '#FF8800',                  # Configurações
            'neon_purple': '#AA00FF',                  # Ajuda
            'text_primary': theme.colors['fg_primary'],
            'text_secondary': theme.colors['fg_secondary'],
            'border': theme.colors['border']
        }
        
        self.create_diagram()
    
    def create_box(self, text, x, y, width, height, color, title=None, command=None):
        """Cria uma caixa interativa"""
        box_frame = tk.Frame(
            self.canvas,
            bg=self.colors['box_bg'],
            highlightbackground=color,
            highlightcolor=color,
            highlightthickness=2,
            relief='flat',
            width=width,
            height=height,
            cursor='hand2' if command else 'arrow'
        )
        box_frame.place(x=x, y=y)
        box_frame.pack_propagate(False)
        
        # Se tiver comando, torna clicável
        if command:
            box_frame.bind('<Button-1>', lambda e: command())
        
        # Título
        if title:
            title_label = tk.Label(
                box_frame,
                text=title,
                font=('Segoe UI', 11, 'bold'),
                fg=color,
                bg=self.colors['box_bg'],
                pady=8
            )
            title_label.pack()
        
        # Conteúdo
        content_label = tk.Label(
            box_frame,
            text=text,
            font=('Segoe UI', 10),
            fg=self.colors['text_primary'],
            bg=self.colors['box_bg'],
            justify='center',
            wraplength=width-20
        )
        content_label.pack(expand=True)
        
        # Efeito hover
        def on_enter(e):
            if command:
                box_frame.configure(highlightbackground=self.colors['neon_yellow'])
        
        def on_leave(e):
            if command:
                box_frame.configure(highlightbackground=color)
        
        box_frame.bind("<Enter>", on_enter)
        box_frame.bind("<Leave>", on_leave)
        
        return box_frame
    
    def create_diagram(self):
        """Cria o diagrama RPG"""
        self.canvas = tk.Canvas(
            self.parent,
            bg=self.colors['bg_primary'],
            highlightthickness=0
        )
        self.canvas.pack(fill='both', expand=True)
        
        # Título épico
        title_label = tk.Label(
            self.canvas,
            text="⚔️ MAPA DA AVENTURA ⚔️",
            font=('Segoe UI', 28, 'bold'),
            fg=self.colors['neon_magenta'],
            bg=self.colors['bg_primary'],
            pady=20
        )
        self.canvas.create_window(500, 40, window=title_label)
        
        # ===== CAIXA INICIAL =====
        self.start_box = self.create_box(
            "Bem-vindo ao\nMeu RPG Assistant",
            x=400, y=100,
            width=200, height=100,
            color=self.colors['neon_cyan'],
            title="🏠 INÍCIO"
        )
        
        # ===== SISTEMA DE DADOS =====
        self.dados_box = self.create_box(
            "Rolagem completa\nVantagem/Desvantagem\nFórmulas personalizadas",
            x=200, y=220,
            width=250, height=100,
            color=self.colors['neon_cyan'],
            title="🎲 SISTEMA DE DADOS",
            command=lambda: self.switch_tab('🎲 DADOS')
        )
        
        # ===== PERSONAGENS =====
        self.personagens_box = self.create_box(
            "Fichas detalhadas\nAtributos e habilidades\nEquipamentos e tesouros",
            x=550, y=220,
            width=250, height=100,
            color=self.colors['neon_green'],
            title="👤 PERSONAGENS",
            command=lambda: self.switch_tab('👤 PERSONAGENS')
        )
        
        # ===== COMBATE =====
        self.combate_box = self.create_box(
            "Controle de iniciativa\nGerenciamento de turnos\nCondições e efeitos",
            x=150, y=350,
            width=250, height=100,
            color=self.colors['neon_yellow'],
            title="⚔️ COMBATE",
            command=lambda: self.switch_tab('⚔️ COMBATE')
        )
        
        # ===== MAGIAS =====
        self.magias_box = self.create_box(
            "Catálogo completo\nFiltros avançados\nPreparação e conjuração",
            x=450, y=350,
            width=250, height=100,
            color=self.colors['neon_magenta'],
            title="✨ MAGIAS",
            command=lambda: self.switch_tab('✨ MAGIAS')
        )
        
        # ===== CONFIGURAÇÕES =====
        self.config_box = self.create_box(
            "Personalize o sistema\nAjuste preferências\nSalve suas configurações",
            x=750, y=350,
            width=250, height=100,
            color=self.colors['neon_orange'],
            title="⚙️ CONFIGURAÇÕES",
            command=lambda: self.switch_tab('⚙️ CONFIGURAÇÕES')
        )
        
        # ===== ÁREA CENTRAL =====
        self.central_box = self.create_box(
            "Sua jornada começa aqui!\n\nExplore todas as ferramentas\npara uma experiência épica",
            x=350, y=480,
            width=300, height=120,
            color=self.colors['neon_purple'],
            title="🎯 CENTRO DE CONTROLE"
        )
        
        # ===== ESTATÍSTICAS =====
        self.stats_box = self.create_box(
            "Personagens: 0\nCombates: 0\nMagias: 42",
            x=200, y=620,
            width=200, height=80,
            color=self.colors['neon_cyan'],
            title="📊 ESTATÍSTICAS"
        )
        
        self.help_box = self.create_box(
            "Precisa de ajuda?\nClique aqui para ver\ntutoriais e dicas",
            x=450, y=620,
            width=200, height=80,
            color=self.colors['neon_green'],
            title="❓ AJUDA",
            command=lambda: messagebox.showinfo("Ajuda", "Em desenvolvimento!")
        )
        
        self.save_box = self.create_box(
            "Último save:\nHá 5 minutos\nClique para salvar",
            x=700, y=620,
            width=200, height=80,
            color=self.colors['neon_orange'],
            title="💾 SALVAMENTO",
            command=lambda: messagebox.showinfo("Salvar", "Todos os dados salvos!")
        )
        
        # Desenhar conexões
        self.draw_connections()
        
        # Efeito especial
        self.add_rpg_effects()
    
    def draw_connections(self):
        """Desenha conexões entre as funcionalidades"""
        # START → Dados e Personagens
        self.canvas.create_line(500, 200, 325, 220, fill=self.colors['neon_cyan'], width=2, arrow=tk.LAST)
        self.canvas.create_line(500, 200, 675, 220, fill=self.colors['neon_cyan'], width=2, arrow=tk.LAST)
        
        # Dados/Personagens → Combate/Magias/Config
        self.canvas.create_line(325, 320, 275, 350, fill=self.colors['neon_cyan'], width=2)
        self.canvas.create_line(325, 320, 575, 350, fill=self.colors['neon_cyan'], width=2)
        self.canvas.create_line(675, 320, 575, 350, fill=self.colors['neon_green'], width=2)
        self.canvas.create_line(675, 320, 875, 350, fill=self.colors['neon_green'], width=2)
        
        # Tudo → Centro
        self.canvas.create_line(275, 450, 500, 480, fill=self.colors['neon_yellow'], width=2)
        self.canvas.create_line(575, 450, 500, 480, fill=self.colors['neon_magenta'], width=2)
        self.canvas.create_line(875, 450, 500, 480, fill=self.colors['neon_orange'], width=2)
        
        # Centro → Estatísticas/Ajuda/Save
        self.canvas.create_line(500, 600, 300, 620, fill=self.colors['neon_purple'], width=2)
        self.canvas.create_line(500, 600, 550, 620, fill=self.colors['neon_purple'], width=2, arrow=tk.LAST)
        self.canvas.create_line(500, 600, 800, 620, fill=self.colors['neon_purple'], width=2)
    
    def add_rpg_effects(self):
        """Adiciona efeitos especiais RPG"""
        # Adicionar partículas mágicas
        for _ in range(15):
            x = random.randint(50, 950)
            y = random.randint(100, 650)
            size = random.randint(1, 3)
            
            self.canvas.create_oval(
                x, y, x+size, y+size,
                fill=random.choice([
                    self.colors['neon_cyan'],
                    self.colors['neon_magenta'],
                    self.colors['neon_green']
                ]),
                outline=''
            )

# ============================================================================
# CLASSE DarkTheme - TEMA ELEGANTE
# ============================================================================

class DarkTheme:
    """Configurações do tema dark elegante - ALTO CONTRASTE"""
    
    def __init__(self, config: Dict[str, Any]):
        self.colors = {
            # Cores de fundo (escuras)
            'bg_primary': '#0A0A14',      # Fundo principal MUITO ESCURO
            'bg_secondary': '#151522',    # Cards/segundário
            'bg_tertiary': '#1E1E2E',     # Elementos destacados
            
            # Cores de texto (claras)
            'fg_primary': '#FFFFFF',      # Texto principal BRANCO PURO
            'fg_secondary': '#CCCCDD',    # Texto secundário
            'fg_disabled': '#8888AA',     # Texto desabilitado
            
            # Cores de destaque (NEON - alto contraste)
            'accent': '#FF00FF',          # Magenta Neon
            'primary': '#00FFFF',         # Ciano Neon
            'secondary': '#00FF00',       # Verde Neon
            'success': '#00FF00',         # Verde
            'warning': '#FFFF00',         # Amarelo
            'error': '#FF0000',           # Vermelho
            
            # Cores para dados
            'dice_critical': '#FFFF00',   # Amarelo VIVO
            'dice_fumble': '#FF0000',     # Vermelho VIVO
            'dice_normal': '#00FFFF',     # Ciano
            
            # Cores utilitárias
            'border': '#444488',          # Bordas
            'hover': '#333355',           # Hover
            'selection': '#5555AA',       # Seleção
            
            # Cores específicas para botões
            'btn_d20': '#00FFFF',         # Ciano para d20
            'btn_d12': '#FF00FF',         # Magenta para d12
            'btn_d10': '#FFFF00',         # Amarelo para d10
            'btn_d8': '#00FF00',          # Verde para d8
            'btn_d6': '#FF8800',          # Laranja para d6
            'btn_d4': '#FF0088',          # Rosa para d4
        }
        
        self.fonts = {
            'title': ('Segoe UI', 20, 'bold'),
            'heading': ('Segoe UI', 16, 'bold'),
            'subheading': ('Segoe UI', 14, 'bold'),
            'normal': ('Segoe UI', 12),
            'small': ('Segoe UI', 10),
            'mono': ('Cascadia Code', 11),
            'dice_large': ('Cascadia Code', 30, 'bold'),
            'dice_result': ('Cascadia Code', 36, 'bold')
        }
# ============================================================================
# CLASSE MainApplication - APLICAÇÃO PRINCIPAL
# ============================================================================

class MainApplication:
    """Aplicação principal com tema dark de alto contraste"""
    
    def __init__(self, root: tk.Tk, config: Dict[str, Any]):
        self.root = root
        self.config = config
        
        # Força tema dark global
        self.force_dark_theme()
        
        self.theme = DarkTheme(config)
        
        # Configura janela com controles personalizados
        self.setup_window()
        
        # Cria interface principal
        self.create_widgets()
        self.setup_bindings()
        
    def force_dark_theme(self):
        """Força o tema dark em todo o tkinter"""
        # Configura cores padrão do tkinter
        self.root.configure(
            bg='#0A0A14',
            highlightbackground='#444488',
            highlightcolor='#FF00FF'
        )
        
        # Configuração global de cores
        self.root.option_add('*background', '#0A0A14')
        self.root.option_add('*foreground', '#FFFFFF')
        self.root.option_add('*activeBackground', '#333355')
        self.root.option_add('*activeForeground', '#FFFFFF')
        self.root.option_add('*selectBackground', '#5555AA')
        self.root.option_add('*selectForeground', '#FFFFFF')
        self.root.option_add('*insertBackground', '#FF00FF')
        self.root.option_add('*highlightBackground', '#0A0A14')
        self.root.option_add('*highlightColor', '#FF00FF')
        self.root.option_add('*troughColor', '#333355')
        self.root.option_add('*borderWidth', 1)
        
    def setup_window(self):
        """Configura a janela principal com controles personalizados"""
        self.root.title("Meu RPG Assistant")
        self.root.geometry("1200x800")
        
        # Remove barra padrão do Windows para criar nossa própria
        self.root.overrideredirect(True)
        
        # Configura fundo
        self.root.configure(bg=self.theme.colors['bg_primary'])
        
        # Cria barra de título personalizada
        self.create_title_bar()
    
    def create_title_bar(self):
        """Cria barra de título personalizada com controles"""
        title_bar = tk.Frame(
            self.root,
            bg=self.theme.colors['bg_secondary'],
            height=40
        )
        title_bar.pack(fill='x')
        title_bar.pack_propagate(False)
        
        # Funções para arrastar janela
        def start_move(event):
            self.x = event.x
            self.y = event.y
            
        def stop_move(event):
            self.x = None
            self.y = None
            
        def do_move(event):
            if hasattr(self, 'x') and hasattr(self, 'y') and self.x is not None and self.y is not None:
                deltax = event.x - self.x
                deltay = event.y - self.y
                x = self.root.winfo_x() + deltax
                y = self.root.winfo_y() + deltay
                self.root.geometry(f"+{x}+{y}")
        
        title_bar.bind("<ButtonPress-1>", start_move)
        title_bar.bind("<ButtonRelease-1>", stop_move)
        title_bar.bind("<B1-Motion>", do_move)
        
        # Logo/Título
        title_label = tk.Label(
            title_bar,
            text="🎲 Meu RPG Assistant",
            font=('Segoe UI', 12, 'bold'),
            fg=self.theme.colors['accent'],
            bg=self.theme.colors['bg_secondary'],
            padx=15
        )
        title_label.pack(side='left')
        
        # Versão
        version_label = tk.Label(
            title_bar,
            text="v1.0.0",
            font=('Segoe UI', 9),
            fg=self.theme.colors['fg_secondary'],
            bg=self.theme.colors['bg_secondary']
        )
        version_label.pack(side='left', padx=5)
        
        # Espaço flexível
        tk.Frame(title_bar, bg=self.theme.colors['bg_secondary']).pack(side='left', fill='x', expand=True)
        
        # Botões de controle da janela
        buttons_frame = tk.Frame(title_bar, bg=self.theme.colors['bg_secondary'])
        buttons_frame.pack(side='right')
        
        # Botão Minimizar
        minimize_btn = tk.Button(
            buttons_frame,
            text="─",
            font=('Segoe UI', 14),
            fg=self.theme.colors['fg_primary'],
            bg=self.theme.colors['bg_secondary'],
            activebackground=self.theme.colors['hover'],
            activeforeground=self.theme.colors['fg_primary'],
            relief='flat',
            borderwidth=0,
            width=3,
            cursor='hand2',
            command=self.root.iconify  # Minimiza
        )
        minimize_btn.pack(side='left', padx=1)
        
        # Botão Maximizar/Restaurar
        self.maximized = False
        self.maximize_btn = tk.Button(
            buttons_frame,
            text="□",
            font=('Segoe UI', 12),
            fg=self.theme.colors['fg_primary'],
            bg=self.theme.colors['bg_secondary'],
            activebackground=self.theme.colors['hover'],
            activeforeground=self.theme.colors['fg_primary'],
            relief='flat',
            borderwidth=0,
            width=3,
            cursor='hand2',
            command=self.toggle_maximize
        )
        self.maximize_btn.pack(side='left', padx=1)
        
        # Botão Fechar
        close_btn = tk.Button(
            buttons_frame,
            text="×",
            font=('Segoe UI', 16),
            fg=self.theme.colors['fg_primary'],
            bg=self.theme.colors['bg_secondary'],
            activebackground='#FF0000',
            activeforeground='#FFFFFF',
            relief='flat',
            borderwidth=0,
            width=3,
            cursor='hand2',
            command=self.confirm_exit
        )
        close_btn.pack(side='left', padx=(1, 15))
    
    def toggle_maximize(self):
        """Alterna entre tela cheia e normal"""
        if not self.maximized:
            # Salva tamanho/posição atual
            self.normal_geometry = self.root.geometry()
            self.root.state('zoomed')  # Tela cheia
            self.maximize_btn.config(text="❐")
            self.maximized = True
            self.update_status("🖥️ Modo tela cheia ativado")
        else:
            self.root.state('normal')  # Volta ao normal
            self.root.geometry(self.normal_geometry)
            self.maximize_btn.config(text="□")
            self.maximized = False
            self.update_status("📱 Modo janela ativado")
    
    def confirm_exit(self):
        """Confirma antes de sair"""
        if messagebox.askyesno(
            "Sair do RPG Assistant",
            "Tem certeza que deseja encerrar a aventura?\n\nDados não salvos serão perdidos!",
            icon='warning'
        ):
            self.root.destroy()
    
    def create_widgets(self):
        """Cria os widgets da interface"""
        # Frame principal com cor de fundo
        self.main_frame = tk.Frame(self.root, bg=self.theme.colors['bg_primary'])
        self.main_frame.pack(fill='both', expand=True, padx=2, pady=2)
        
        # Cabeçalho
        self.create_header()
        
        # Container para as abas
        tab_container = tk.Frame(self.main_frame, bg=self.theme.colors['bg_primary'])
        tab_container.pack(fill='both', expand=True, padx=10, pady=(0, 10))
        
        # Notebook (abas) personalizado
        self.create_custom_notebook(tab_container)
        
        # Barra de status
        self.create_status_bar()
    
    def create_header(self):
        """Cria o cabeçalho da aplicação"""
        header_frame = tk.Frame(
            self.main_frame,
            bg=self.theme.colors['bg_secondary'],
            height=70,
            relief='flat'
        )
        header_frame.pack(fill='x', pady=(0, 10))
        header_frame.pack_propagate(False)
        
        # Título com efeito
        title_frame = tk.Frame(header_frame, bg=self.theme.colors['bg_secondary'])
        title_frame.pack(side='left', padx=20)
        
        # Ícone
        icon_label = tk.Label(
            title_frame,
            text="⚔️",
            font=('Segoe UI Symbol', 28),
            fg=self.theme.colors['accent'],
            bg=self.theme.colors['bg_secondary']
        )
        icon_label.pack(side='left', padx=(0, 10))
        
        # Texto do título
        title_label = tk.Label(
            title_frame,
            text="MEU RPG ASSISTANT",
            font=self.theme.fonts['title'],
            fg=self.theme.colors['accent'],
            bg=self.theme.colors['bg_secondary']
        )
        title_label.pack(side='left')
        
        # Botões do cabeçalho
        button_frame = tk.Frame(header_frame, bg=self.theme.colors['bg_secondary'])
        button_frame.pack(side='right', padx=20)
        
        # Botão Salvar
        save_btn = self.create_styled_button(
            button_frame,
            "💾 SALVAR",
            self.theme.colors['primary'],
            self.save_all
        )
        save_btn.pack(side='left', padx=5)
        
        # Botão Recarregar
        reload_btn = self.create_styled_button(
            button_frame,
            "🔄 RECARREGAR",
            self.theme.colors['secondary'],
            self.reload_data
        )
        reload_btn.pack(side='left', padx=5)
        
        # Botão Ajuda
        help_btn = self.create_styled_button(
            button_frame,
            "❓ AJUDA",
            self.theme.colors['accent'],
            self.show_help
        )
        help_btn.pack(side='left', padx=5)
    def create_styled_button(self, parent, text, bg_color, command):
        """Cria um botão estilizado"""
        return tk.Button(
            parent,
            text=text,
            font=self.theme.fonts['normal'],
            bg=bg_color,
            fg=self.theme.colors['bg_primary'],
            activebackground=self.theme.colors['accent'],
            activeforeground=self.theme.colors['bg_primary'],
            relief='raised',
            borderwidth=2,
            padx=20,
            pady=10,
            cursor='hand2',
            command=command
        )
    
    def create_custom_notebook(self, parent):
        """Cria um notebook personalizado (sem usar ttk)"""
        # Frame para os botões das abas
        self.tab_buttons_frame = tk.Frame(
            parent,
            bg=self.theme.colors['bg_secondary'],
            height=50
        )
        self.tab_buttons_frame.pack(fill='x', pady=(0, 2))
        self.tab_buttons_frame.pack_propagate(False)
        
        # Frame para o conteúdo das abas
        self.tab_content_frame = tk.Frame(
            parent,
            bg=self.theme.colors['bg_primary'],
            relief='flat'
        )
        self.tab_content_frame.pack(fill='both', expand=True)
        
        # Botões das abas (COM HOME COMO PRIMEIRA)
        self.tabs = {}
        self.current_tab = None
        
        tab_definitions = [
            ('🏠 HOME', self.create_home_tab, self.theme.colors['accent']),
            ('🎲 DADOS', self.create_dice_tab, self.theme.colors['primary']),
            ('👤 PERSONAGENS', self.create_characters_tab, self.theme.colors['secondary']),
            ('⚔️ COMBATE', self.create_combat_tab, self.theme.colors['error']),
            ('✨ MAGIAS', self.create_spells_tab, self.theme.colors['warning']),
            ('⚙️ CONFIGURAÇÕES', self.create_settings_tab, self.theme.colors['fg_secondary'])
        ]
        
        for i, (name, creator, color) in enumerate(tab_definitions):
            btn = tk.Button(
                self.tab_buttons_frame,
                text=name,
                font=self.theme.fonts['normal'],
                bg=self.theme.colors['bg_secondary'],
                fg=self.theme.colors['fg_secondary'],
                activebackground=color,
                activeforeground=self.theme.colors['bg_primary'],
                relief='flat',
                borderwidth=0,
                padx=20,
                pady=15,
                cursor='hand2',
                command=lambda c=creator, n=name: self.switch_tab(c, n)
            )
            btn.pack(side='left')
            self.tabs[name] = {'button': btn, 'creator': creator, 'color': color}
        
        # Inicia com a HOME
        self.switch_tab(self.create_home_tab, '🏠 HOME')
    
    def switch_tab(self, tab_creator, tab_name):
        """Alterna entre as abas"""
        # Limpa o conteúdo atual
        for widget in self.tab_content_frame.winfo_children():
            widget.destroy()
        
        # Atualiza os botões
        for name, tab_info in self.tabs.items():
            if name == tab_name:
                tab_info['button'].config(
                    bg=tab_info['color'],
                    fg=self.theme.colors['bg_primary'],
                    font=('Segoe UI', 12, 'bold')
                )
            else:
                tab_info['button'].config(
                    bg=self.theme.colors['bg_secondary'],
                    fg=self.theme.colors['fg_secondary'],
                    font=self.theme.fonts['normal']
                )
        
        # Cria o conteúdo da nova aba
        self.current_tab = tab_name
        tab_creator()
        
        # Atualiza status
#         self.update_status(f"📁 Aba ativa: {tab_name}")
    
    def switch_to_tab(self, tab_name):
        """Alterna para uma aba específica (para usar do diagrama)"""
        tab_map = {
            '🎲 DADOS': self.create_dice_tab,
            '👤 PERSONAGENS': self.create_characters_tab,
            '⚔️ COMBATE': self.create_combat_tab,
            '✨ MAGIAS': self.create_spells_tab,
            '⚙️ CONFIGURAÇÕES': self.create_settings_tab
        }
        
        if tab_name in tab_map:
            self.switch_tab(tab_map[tab_name], tab_name)
    
    def create_home_tab(self):
        """Cria a tela inicial com diagrama épico"""
        home_frame = tk.Frame(
            self.tab_content_frame,
            bg=self.theme.colors['bg_primary']
        )
        home_frame.pack(fill='both', expand=True)
        
        # Usa o diagrama RPG
        self.diagram = RPGDiagramHome(
            home_frame,
            self.theme,
            self.switch_to_tab
        )
    
    def create_dice_tab(self):
        """Cria a aba de rolagem de dados - VISÃO DRAMÁTICA"""
        # Frame principal da aba
        dice_frame = tk.Frame(
            self.tab_content_frame,
            bg=self.theme.colors['bg_primary']
        )
        dice_frame.pack(fill='both', expand=True)
        
        # Título da aba
        title_frame = tk.Frame(dice_frame, bg=self.theme.colors['bg_primary'])
        title_frame.pack(pady=20)
        
        tk.Label(
            title_frame,
            text="🎯 SISTEMA DE ROLAGEM 🎯",
            font=('Segoe UI', 24, 'bold'),
            fg=self.theme.colors['accent'],
            bg=self.theme.colors['bg_primary']
        ).pack()
        
        tk.Label(
            title_frame,
            text="O destino aguarda sua jogada",
            font=self.theme.fonts['subheading'],
            fg=self.theme.colors['fg_secondary'],
            bg=self.theme.colors['bg_primary']
        ).pack(pady=5)
        
        # Container principal com duas colunas
        main_container = tk.Frame(dice_frame, bg=self.theme.colors['bg_primary'])
        main_container.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Coluna esquerda - Controles
        left_column = tk.Frame(main_container, bg=self.theme.colors['bg_primary'])
        left_column.pack(side='left', fill='both', expand=True, padx=(0, 10))
        
        # Dados Comuns
        common_frame = tk.Frame(
            left_column,
            bg=self.theme.colors['bg_secondary'],
            relief='ridge',
            borderwidth=3
        )
        common_frame.pack(fill='x', pady=(0, 15))
        
        tk.Label(
            common_frame,
            text="🎲 DADOS COMUNS",
            font=self.theme.fonts['heading'],
            fg=self.theme.colors['primary'],
            bg=self.theme.colors['bg_secondary'],
            pady=10
        ).pack()
        
        # Grid para botões de dados
        button_grid = tk.Frame(common_frame, bg=self.theme.colors['bg_secondary'])
        button_grid.pack(padx=20, pady=(0, 15))
        
        dice_configs = [
            ("d20", "🎲 d20", self.theme.colors['btn_d20']),
            ("d12", "🎲 d12", self.theme.colors['btn_d12']),
            ("d10", "🎲 d10", self.theme.colors['btn_d10']),
            ("d8", "🎲 d8", self.theme.colors['btn_d8']),
            ("d6", "🎲 d6", self.theme.colors['btn_d6']),
            ("d4", "🎲 d4", self.theme.colors['btn_d4'])
        ]
        
        for i, (dice_type, label, color) in enumerate(dice_configs):
            row = i // 2
            col = i % 2
            
            btn = tk.Button(
                button_grid,
                text=label,
                font=self.theme.fonts['normal'],
                bg=color,
                fg=self.theme.colors['bg_primary'],
                activebackground=self.theme.colors['accent'],
                activeforeground=self.theme.colors['bg_primary'],
                relief='raised',
                borderwidth=2,
                padx=30,
                pady=12,
                cursor='hand2',
                command=lambda dt=dice_type: self.roll_dice(dt)
            )
            btn.grid(row=row, column=col, padx=10, pady=10, sticky='ew')
        
        # Rolagens Especiais
        special_frame = tk.Frame(
            left_column,
            bg=self.theme.colors['bg_secondary'],
            relief='ridge',
            borderwidth=3
        )
        special_frame.pack(fill='x', pady=(0, 15))
        
        tk.Label(
            special_frame,
            text="⚡ ROLAGENS ESPECIAIS",
            font=self.theme.fonts['heading'],
            fg=self.theme.colors['warning'],
            bg=self.theme.colors['bg_secondary'],
            pady=10
        ).pack()
        
        special_buttons = tk.Frame(special_frame, bg=self.theme.colors['bg_secondary'])
        special_buttons.pack(padx=20, pady=(0, 15))
        
        # Vantagem
        advantage_btn = tk.Button(
            special_buttons,
            text="📈 VANTAGEM",
            font=self.theme.fonts['normal'],
            bg=self.theme.colors['success'],
            fg=self.theme.colors['bg_primary'],
            activebackground=self.theme.colors['accent'],
            activeforeground=self.theme.colors['bg_primary'],
            relief='raised',
            borderwidth=2,
            padx=40,
            pady=12,
            cursor='hand2',
            command=lambda: self.roll_special('vantagem')
        )
        advantage_btn.pack(side='left', padx=5, pady=10, fill='x', expand=True)
        
        # Desvantagem
        disadvantage_btn = tk.Button(
            special_buttons,
            text="📉 DESVANTAGEM",
            font=self.theme.fonts['normal'],
            bg=self.theme.colors['error'],
            fg=self.theme.colors['bg_primary'],
            activebackground=self.theme.colors['accent'],
            activeforeground=self.theme.colors['bg_primary'],
            relief='raised',
            borderwidth=2,
            padx=40,
            pady=12,
            cursor='hand2',
            command=lambda: self.roll_special('desvantagem')
        )
        disadvantage_btn.pack(side='left', padx=5, pady=10, fill='x', expand=True)
        
        # Rolagem Personalizada
        custom_frame = tk.Frame(
            left_column,
            bg=self.theme.colors['bg_secondary'],
            relief='ridge',
            borderwidth=3
        )
        custom_frame.pack(fill='x')
        
        tk.Label(
            custom_frame,
            text="🎯 ROLAGEM PERSONALIZADA",
            font=self.theme.fonts['heading'],
            fg=self.theme.colors['accent'],
            bg=self.theme.colors['bg_secondary'],
            pady=10
        ).pack()
        
        custom_input_frame = tk.Frame(custom_frame, bg=self.theme.colors['bg_secondary'])
        custom_input_frame.pack(padx=20, pady=(0, 15))
        
        tk.Label(
            custom_input_frame,
            text="Fórmula:",
            font=self.theme.fonts['normal'],
            fg=self.theme.colors['fg_primary'],
            bg=self.theme.colors['bg_secondary']
        ).pack(side='left', padx=(0, 10))
        
        self.custom_dice_entry = tk.Entry(
            custom_input_frame,
            font=self.theme.fonts['mono'],
            bg=self.theme.colors['bg_tertiary'],
            fg=self.theme.colors['fg_primary'],
            insertbackground=self.theme.colors['accent'],
            relief='sunken',
            borderwidth=2,
            width=20
        )
        self.custom_dice_entry.pack(side='left', padx=5)
        self.custom_dice_entry.insert(0, "2d6+3")
        
        custom_btn = tk.Button(
            custom_input_frame,
            text="🎲 ROLAR",
            font=self.theme.fonts['normal'],
            bg=self.theme.colors['accent'],
            fg=self.theme.colors['bg_primary'],
            activebackground=self.theme.colors['primary'],
            activeforeground=self.theme.colors['bg_primary'],
            relief='raised',
            borderwidth=2,
            padx=30,
            pady=8,
            cursor='hand2',
            command=self.roll_custom
        )
        custom_btn.pack(side='left', padx=5)
        
        # Coluna direita - Resultado
        right_column = tk.Frame(main_container, bg=self.theme.colors['bg_primary'])
        right_column.pack(side='right', fill='both', expand=True, padx=(10, 0))
        
        # Área de resultado
        result_container = tk.Frame(
            right_column,
            bg=self.theme.colors['bg_tertiary'],
            relief='ridge',
            borderwidth=4
        )
        result_container.pack(fill='both', expand=True)
        
        # Título do resultado
        tk.Label(
            result_container,
            text="RESULTADO",
            font=self.theme.fonts['heading'],
            fg=self.theme.colors['primary'],
            bg=self.theme.colors['bg_tertiary'],
            pady=10
        ).pack()
        
        # Área do resultado (central)
        self.dice_result = tk.Label(
            result_container,
            text="🎲\nAGUARDANDO\nROLAGEM",
            font=('Cascadia Code', 42, 'bold'),
            fg=self.theme.colors['fg_secondary'],
            bg=self.theme.colors['bg_tertiary'],
            justify='center',
            wraplength=400
        )
        self.dice_result.pack(expand=True, fill='both', padx=20, pady=20)
        
        # Controles do resultado
        result_controls = tk.Frame(result_container, bg=self.theme.colors['bg_tertiary'])
        result_controls.pack(pady=(0, 20))
        
        # Botão Limpar
        clear_btn = tk.Button(
            result_controls,
            text="🧹 LIMPAR",
            font=self.theme.fonts['normal'],
            bg=self.theme.colors['warning'],
            fg=self.theme.colors['bg_primary'],
            activebackground=self.theme.colors['accent'],
            activeforeground=self.theme.colors['bg_primary'],
            relief='raised',
            borderwidth=2,
            padx=30,
            pady=10,
            cursor='hand2',
            command=self.clear_dice_result
        )
        clear_btn.pack(side='left', padx=10)
        
        # Botão Histórico
        history_btn = tk.Button(
            result_controls,
            text="📜 HISTÓRICO",
            font=self.theme.fonts['normal'],
            bg=self.theme.colors['primary'],
            fg=self.theme.colors['bg_primary'],
            activebackground=self.theme.colors['accent'],
            activeforeground=self.theme.colors['bg_primary'],
            relief='raised',
            borderwidth=2,
            padx=30,
            pady=10,
            cursor='hand2',
            command=self.show_dice_history
        )
        history_btn.pack(side='left', padx=10)
    def create_characters_tab(self):
        """Cria a aba de personagens"""
        char_frame = tk.Frame(
            self.tab_content_frame,
            bg=self.theme.colors['bg_primary']
        )
        char_frame.pack(fill='both', expand=True)
        
        tk.Label(
            char_frame,
            text="👤 GERENCIAMENTO DE PERSONAGENS",
            font=self.theme.fonts['heading'],
            fg=self.theme.colors['secondary'],
            bg=self.theme.colors['bg_primary'],
            pady=50
        ).pack()
        
        tk.Label(
            char_frame,
            text="Em desenvolvimento...",
            font=self.theme.fonts['normal'],
            fg=self.theme.colors['fg_secondary'],
            bg=self.theme.colors['bg_primary']
        ).pack()
    
    def create_combat_tab(self):
        """Cria a aba de combate"""
        combat_frame = tk.Frame(
            self.tab_content_frame,
            bg=self.theme.colors['bg_primary']
        )
        combat_frame.pack(fill='both', expand=True)
        
        tk.Label(
            combat_frame,
            text="⚔️ CONTROLE DE COMBATE",
            font=self.theme.fonts['heading'],
            fg=self.theme.colors['error'],
            bg=self.theme.colors['bg_primary'],
            pady=50
        ).pack()
        
        tk.Label(
            combat_frame,
            text="Em desenvolvimento...",
            font=self.theme.fonts['normal'],
            fg=self.theme.colors['fg_secondary'],
            bg=self.theme.colors['bg_primary']
        ).pack()
    
    def create_spells_tab(self):
        """Cria a aba de magias"""
        spells_frame = tk.Frame(
            self.tab_content_frame,
            bg=self.theme.colors['bg_primary']
        )
        spells_frame.pack(fill='both', expand=True)
        
        tk.Label(
            spells_frame,
            text="✨ CATÁLOGO DE MAGIAS",
            font=self.theme.fonts['heading'],
            fg=self.theme.colors['accent'],
            bg=self.theme.colors['bg_primary'],
            pady=50
        ).pack()
        
        tk.Label(
            spells_frame,
            text="Em desenvolvimento...",
            font=self.theme.fonts['normal'],
            fg=self.theme.colors['fg_secondary'],
            bg=self.theme.colors['bg_primary']
        ).pack()
    
    def create_settings_tab(self):
        """Cria a aba de configurações"""
        settings_frame = tk.Frame(
            self.tab_content_frame,
            bg=self.theme.colors['bg_primary']
        )
        settings_frame.pack(fill='both', expand=True)
        
        tk.Label(
            settings_frame,
            text="⚙️ CONFIGURAÇÕES",
            font=self.theme.fonts['heading'],
            fg=self.theme.colors['warning'],
            bg=self.theme.colors['bg_primary'],
            pady=50
        ).pack()
        
        tk.Label(
            settings_frame,
            text="Em desenvolvimento...",
            font=self.theme.fonts['normal'],
            fg=self.theme.colors['fg_secondary'],
            bg=self.theme.colors['bg_primary']
        ).pack()
        
        # Botão Sair
        quit_btn = tk.Button(
            settings_frame,
            text="🚪 SAIR",
            font=self.theme.fonts['normal'],
            bg=self.theme.colors['error'],
            fg=self.theme.colors['bg_primary'],
            command=self.root.quit,
            padx=40,
            pady=15
        )
        quit_btn.pack(pady=20)
    
    def create_status_bar(self):
        """Cria a barra de status"""
        self.status_bar = tk.Frame(
            self.main_frame,
            bg=self.theme.colors['bg_secondary'],
            height=30
        )
        self.status_bar.pack(fill='x', side='bottom')
        self.status_bar.pack_propagate(False)
        
        self.status_label = tk.Label(
            self.status_bar,
            text="✅ Sistema de dados pronto para uso!",
            font=self.theme.fonts['small'],
            fg=self.theme.colors['success'],
            bg=self.theme.colors['bg_secondary']
        )
        self.status_label.pack(side='left', padx=10)
    
    def setup_bindings(self):
        """Configura atalhos de teclado"""
        self.root.bind('<Control-s>', lambda e: self.save_all())
        self.root.bind('<F5>', lambda e: self.reload_data())
        self.root.bind('<Control-d>', lambda e: self.roll_custom())
    
    # ===== SISTEMA DE DADOS =====
    
    def roll_dice(self, dice_type):
        """Rola um dado específico - VERSÃO ÉPICA"""
        dice_map = {
            'd20': 20,
            'd12': 12,
            'd10': 10,
            'd8': 8,
            'd6': 6,
            'd4': 4
        }
        
        if dice_type in dice_map:
            max_value = dice_map[dice_type]
            result = random.randint(1, max_value)
            
            # Efeitos especiais para d20
            if dice_type == 'd20':
                if result == 20:
                    messages = [
                        "⚔️ ACERTO CRÍTICO! ⚔️",
                        "✨ DESTINO MANIFESTO! ✨",
                        "🔥 PODER SUPREMO! 🔥",
                        "🌟 SORTE DOS DEUSES! 🌟"
                    ]
                    message = random.choice(messages)
                    
                    self.dice_result.config(
                        text=f"{message}\n\n{result}",
                        fg=self.theme.colors['dice_critical'],
                        font=('Cascadia Code', 36, 'bold')
                    )
                    self.update_status(f"⚔️ ACERTO CRÍTICO! → {result}")
                    
                elif result == 1:
                    messages = [
                        "💀 FALHA CRÍTICA! 💀",
                        "🌑 TREVAS ABSOLUTAS! 🌑",
                        "☠️ AZAR INCLEMENTE! ☠️",
                        "💥 DESASTRE TOTAL! 💥"
                    ]
                    message = random.choice(messages)
                    
                    self.dice_result.config(
                        text=f"{message}\n\n{result}",
                        fg=self.theme.colors['dice_fumble'],
                        font=('Cascadia Code', 36, 'bold')
                    )
                    self.update_status(f"💀 FALHA CRÍTICA! → {result}")
                    
                elif result >= 15:
                    self.dice_result.config(
                        text=f"✅ EXCELENTE!\n\n{result}",
                        fg=self.theme.colors['success'],
                        font=('Cascadia Code', 42, 'bold')
                    )
                    self.update_status(f"✅ Bom resultado no d20: {result}")
                    
                elif result <= 5:
                    self.dice_result.config(
                        text=f"⚠️ RESULTADO BAIXO\n\n{result}",
                        fg=self.theme.colors['warning'],
                        font=('Cascadia Code', 38, 'bold')
                    )
                    self.update_status(f"⚠️ Resultado baixo no d20: {result}")
                    
                else:
                    self.dice_result.config(
                        text=f"🎲 d20\n\n{result}",
                        fg=self.theme.colors['dice_normal'],
                        font=('Cascadia Code', 42, 'bold')
                    )
                    self.update_status(f"🎲 Rolado d20: {result}")
                    
            else:
                # Outros dados
                self.dice_result.config(
                    text=f"🎲 {dice_type.upper()}\n\n{result}",
                    fg=self.theme.colors['btn_' + dice_type],
                    font=('Cascadia Code', 42, 'bold')
                )
                self.update_status(f"🎲 Rolado {dice_type}: {result}")
                
        else:
            self.dice_result.config(
                text="❌ DADO INVÁLIDO",
                fg=self.theme.colors['error'],
                font=('Cascadia Code', 32, 'bold')
            )
    
    def roll_special(self, special_type):
        """Rola com vantagem ou desvantagem"""
        roll1 = random.randint(1, 20)
        roll2 = random.randint(1, 20)
        
        if special_type == 'vantagem':
            result = max(roll1, roll2)
            
            if result == 20:
                self.dice_result.config(
                    text=f"⚔️ CRÍTICO COM VANTAGEM! ⚔️\n\n{roll1}, {roll2}\n→ {result}",
                    fg=self.theme.colors['dice_critical'],
                    font=('Cascadia Code', 28, 'bold')
                )
                self.update_status(f"⚔️ Crítico com vantagem! {roll1}, {roll2} → {result}")
            else:
                self.dice_result.config(
                    text=f"📈 VANTAGEM\n\n{roll1}, {roll2}\n→ {result}",
                    fg=self.theme.colors['success'],
                    font=('Cascadia Code', 32, 'bold')
                )
                self.update_status(f"📈 Vantagem: {roll1}, {roll2} → {result}")
                
        else:  # desvantagem
            result = min(roll1, roll2)
            
            if result == 1:
                self.dice_result.config(
                    text=f"💀 FALHA CRÍTICA COM DESVANTAGEM! 💀\n\n{roll1}, {roll2}\n→ {result}",
                    fg=self.theme.colors['dice_fumble'],
                    font=('Cascadia Code', 28, 'bold')
                )
                self.update_status(f"💀 Falha crítica com desvantagem! {roll1}, {roll2} → {result}")
            else:
                self.dice_result.config(
                    text=f"📉 DESVANTAGEM\n\n{roll1}, {roll2}\n→ {result}",
                    fg=self.theme.colors['error'],
                    font=('Cascadia Code', 32, 'bold')
                )
                self.update_status(f"📉 Desvantagem: {roll1}, {roll2} → {result}")
    def roll_custom(self):
        """Rola dados personalizados"""
        formula = self.custom_dice_entry.get().strip()
        
        try:
            match = re.match(r'(\d*)d(\d+)([+-]\d+)?', formula.lower().replace(' ', ''))
            
            if not match:
                raise ValueError("Formato inválido")
            
            num_dice = int(match.group(1)) if match.group(1) else 1
            dice_type = int(match.group(2))
            modifier = int(match.group(3)) if match.group(3) else 0
            
            rolls = [random.randint(1, dice_type) for _ in range(num_dice)]
            total = sum(rolls) + modifier
            
            rolls_str = ' + '.join(str(r) for r in rolls)
            if modifier != 0:
                rolls_str += f" {'+' if modifier >= 0 else ''}{modifier}"
            
            self.dice_result.config(
                text=f"{formula}\n\n{rolls_str}\n= {total}",
                fg=self.theme.colors['primary'],
                font=('Cascadia Code', 28, 'bold')
            )
            self.update_status(f"🎲 {formula} = {total}")
            
        except:
            self.dice_result.config(
                text=f"❌ FÓRMULA INVÁLIDA\n\n{formula}",
                fg=self.theme.colors['error'],
                font=('Cascadia Code', 24, 'bold')
            )
    
    def clear_dice_result(self):
        """Limpa o resultado dos dados"""
        self.dice_result.config(
            text="🎲\nAGUARDANDO\nROLAGEM",
            fg=self.theme.colors['fg_secondary'],
            font=('Cascadia Code', 42, 'bold')
        )
        self.update_status("🧹 Resultado limpo")
    
    def show_dice_history(self):
        """Mostra histórico de rolagens"""
        messagebox.showinfo(
            "Histórico",
            "📜 Funcionalidade em desenvolvimento!\n\nEm breve: histórico completo de todas as rolagens."
        )
        self.update_status("📜 Histórico de dados")
    
    # ===== MÉTODOS UTILITÁRIOS =====
    
def update_status(self, message: str):
    """Atualiza a barra de status"""
    try:
        # Verifica se a barra de status já foi criada
        if hasattr(self, 'status_label') and self.status_label:
            self.status_label.config(text=f"📢 {message}")
        else:
            # Se não existe ainda, apenas imprime no console
            print(f"Status: {message}")
    except Exception as e:
        # Em caso de erro, não crasha o programa
        print(f"Erro ao atualizar status: {e}")
    def save_all(self):
        """Salva tudo"""
        self.update_status("💾 Salvando todos os dados...")
        messagebox.showinfo("Salvar", "✅ Todos os dados foram salvos!")
    
    def reload_data(self):
        """Recarrega todos os dados"""
        self.update_status("🔄 Recarregando dados...")
        messagebox.showinfo("Recarregar", "✅ Dados recarregados com sucesso!")
    
    def show_help(self):
        """Mostra a tela de ajuda"""
        help_text = """
        ⚔️ MEU RPG ASSISTANT - AJUDA ⚔️
        
        🎲 SISTEMA DE DADOS:
        • Clique nos botões coloridos para rolar dados rápidos
        • Use VANTAGEM/DESVANTAGEM para situações especiais
        • Digite fórmulas como: 2d6+3, 1d20+5, 4d8
        
        👤 PERSONAGENS:
        • Gerencie fichas completas de personagem
        • Atributos, habilidades, equipamentos
        • Salvamento automático
        
        ⚔️ COMBATE:
        • Controle de iniciativa e turnos
        • Acompanhamento de PV e condições
        • Gerenciamento de encontros
        
        ✨ MAGIAS:
        • Catálogo completo de magias D&D 5e
        • Filtros por nível, escola e classe
        • Detalhes completos de cada magia
        
        ⚙️ CONFIGURAÇÕES:
        • Personalize o tema visual
        • Ajuste preferências do sistema
        • Configure auto-save
        
        🎮 ATALHOS:
        Ctrl+S: Salvar tudo
        F5: Recarregar dados
        Ctrl+D: Rolar personalizado
        """
        messagebox.showinfo("❓ AJUDA - MEU RPG ASSISTANT", help_text)
        self.update_status("❓ Ajuda exibida")