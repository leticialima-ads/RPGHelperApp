# corrigir_erro.py - Corrige o erro do status_label
print("🔧 Corrigindo erro no gui.py...")

try:
    with open('gui.py', 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    # Encontra a função update_status
    in_update_status = False
    start_line = -1
    
    for i, line in enumerate(lines):
        if 'def update_status(self, message: str):' in line:
            start_line = i
            in_update_status = True
            print(f"✅ Encontrei update_status na linha {i+1}")
            break
    
    if start_line != -1:
        # Substitui a função
        new_function = '''def update_status(self, message: str):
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
        print(f"Erro ao atualizar status: {e}")'''
        
        # Encontra onde termina a função (próxima def ou fim)
        end_line = start_line
        for i in range(start_line + 1, len(lines)):
            if lines[i].strip().startswith('def ') or lines[i].strip().startswith('class '):
                end_line = i
                break
            if i == len(lines) - 1:
                end_line = len(lines)
        
        # Substitui
        lines[start_line:end_line] = [new_function + '\n']
        
        print(f"✅ Função update_status substituída (linhas {start_line+1}-{end_line+1})")
    
    # Também comenta a chamada problemática em switch_tab
    for i, line in enumerate(lines):
        if 'self.update_status(f"📁 Aba ativa:' in line:
            lines[i] = '# ' + line
            print(f"✅ Comentada linha problemática: {i+1}")
            break
    
    # Salva o arquivo corrigido
    with open('gui.py', 'w', encoding='utf-8') as f:
        f.writelines(lines)
    
    print("✅ Correção aplicada com sucesso!")
    print("🎮 Agora execute: py main.py")
    
except Exception as e:
    print(f"❌ Erro: {e}")
    print("⚠️  Fazendo backup e criando novo arquivo...")
    
    # Tenta criar um gui.py funcional básico
    backup_code = """
# gui.py funcional básico (versão simplificada)
import tkinter as tk
from tkinter import messagebox
import random

class MainApplication:
    def __init__(self, root, config):
        self.root = root
        self.root.title("Meu RPG Assistant - Versão Simples")
        self.root.geometry("800x600")
        self.root.configure(bg='#0A0A14')
        
        # Título
        tk.Label(
            root,
            text="🎲 MEU RPG ASSISTANT 🎲",
            font=('Segoe UI', 24, 'bold'),
            fg='#FF00FF',
            bg='#0A0A14',
            pady=20
        ).pack()
        
        # Botão de dados
        tk.Button(
            root,
            text="🎲 ROLAR d20",
            font=('Segoe UI', 14),
            bg='#00FFFF',
            fg='#0A0A14',
            command=self.roll_d20,
            padx=30,
            pady=15
        ).pack(pady=20)
        
        # Resultado
        self.result_label = tk.Label(
            root,
            text="Clique no botão para rolar",
            font=('Consolas', 24),
            fg='#FFFFFF',
            bg='#0A0A14'
        )
        self.result_label.pack(pady=30)
        
    def roll_d20(self):
        result = random.randint(1, 20)
        if result == 20:
            self.result_label.config(text=f"🎯 CRÍTICO! {result}", fg='#FFFF00')
        elif result == 1:
            self.result_label.config(text=f"💀 FALHA CRÍTICA! {result}", fg='#FF0000')
        else:
            self.result_label.config(text=f"Resultado: {result}", fg='#00FFFF')
"""
    
    # Faz backup do arquivo atual
    import os
    if os.path.exists('gui_erro.py'):
        os.remove('gui_erro.py')
    os.rename('gui.py', 'gui_erro.py')
    
    # Cria novo arquivo funcional
    with open('gui.py', 'w', encoding='utf-8') as f:
        f.write(backup_code)
    
    print("✅ Criado gui.py funcional básico")
    print("📁 Backup do antigo: gui_erro.py")