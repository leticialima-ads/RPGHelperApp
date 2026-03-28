# fix_gui.py - Corrige automaticamente o gui.py
import re

print("🔧 Corrigindo gui.py...")

with open('gui.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Corrige a função update_status
correct_function = '''def update_status(self, message: str):
    """Atualiza a mensagem na barra de status"""
    if hasattr(self, 'status_label'):
        self.status_label.config(text=message)
    logger.log(f"Status: {message}")'''

# Substitui qualquer versão errada
content = re.sub(
    r'def update_status\(self, message: str\):.*?logger\.log\(f"Status: {message}"\)',
    correct_function,
    content,
    flags=re.DOTALL
)

with open('gui.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("✅ Correção aplicada com sucesso!")
print("🎮 Agora execute: py main.py")