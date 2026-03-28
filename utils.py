"""
Utils - Funções utilitárias e configurações
"""

import json
import os
import sys
from datetime import datetime
from typing import Dict, Any, Optional
import hashlib

# Configurações padrão
DEFAULT_CONFIG = {
    "theme": {
        "mode": "dark",
        "primary_color": "#2E86AB",
        "secondary_color": "#A23B72",
        "background_color": "#1E1E2E",
        "foreground_color": "#CDD6F4",
        "accent_color": "#CBA6F7"
    },
    "game": {
        "system": "D&D 5e",
        "dice_animation": True,
        "auto_save": True,
        "auto_save_interval": 300  # segundos
    },
    "ui": {
        "font_family": "Segoe UI",
        "font_size": 11,
        "animation_speed": "medium"
    }
}

def setup_directories():
    """Cria a estrutura de diretórios necessária"""
    directories = [
        "saves/personagens",
        "saves/magias", 
        "saves/autosave",
        "assets/icons",
        "assets/fonts",
        "logs"
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        
    # Cria config.json se não existir
    config_path = "saves/config.json"
    if not os.path.exists(config_path):
        save_config(DEFAULT_CONFIG)

def load_config() -> Dict[str, Any]:
    """Carrega as configurações do arquivo"""
    config_path = "saves/config.json"
    
    if not os.path.exists(config_path):
        return DEFAULT_CONFIG.copy()
    
    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            config = json.load(f)
            
        # Mescla com configurações padrão para garantir todas as chaves existam
        merged_config = merge_dicts(DEFAULT_CONFIG, config)
        return merged_config
    except Exception as e:
        print(f"Erro ao carregar configurações: {e}")
        return DEFAULT_CONFIG.copy()

def save_config(config: Dict[str, Any]):
    """Salva as configurações no arquivo"""
    config_path = "saves/config.json"
    
    try:
        with open(config_path, 'w', encoding='utf-8') as f:
            json.dump(config, f, indent=4, ensure_ascii=False)
        return True
    except Exception as e:
        print(f"Erro ao salvar configurações: {e}")
        return False

def merge_dicts(default: Dict, custom: Dict) -> Dict:
    """Mescla dois dicionários recursivamente"""
    result = default.copy()
    
    for key, value in custom.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = merge_dicts(result[key], value)
        else:
            result[key] = value
    
    return result

def generate_id(name: str) -> str:
    """Gera um ID único baseado no nome e timestamp"""
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S%f")
    unique_string = f"{name}_{timestamp}"
    return hashlib.md5(unique_string.encode()).hexdigest()[:8]

def format_dice_roll(rolls: list, total: int, advantage: bool = False) -> str:
    """Formata o resultado de uma rolagem de dados"""
    if advantage:
        return f"🎲 Vantagem: {rolls} = {total}"
    return f"🎲 {rolls} = {total}"

class Logger:
    """Classe para logging do sistema"""
    
    def __init__(self, log_file: str = "logs/rpg_assistant.log"):
        self.log_file = log_file
        
    def log(self, message: str, level: str = "INFO"):
        """Registra uma mensagem no log"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}] [{level}] {message}\n"
        
        try:
            with open(self.log_file, 'a', encoding='utf-8') as f:
                f.write(log_entry)
        except:
            pass
            
        # Também imprime no console
        print(log_entry.strip())

# Instância global do logger
logger = Logger()