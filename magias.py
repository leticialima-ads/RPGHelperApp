"""
Sistema de Gerenciamento de Magias
"""

import json
import os
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, asdict, field
from enum import Enum
from datetime import datetime

from utils import generate_id, logger

class EscolaMagia(Enum):
    """Escolas de magia D&D 5e"""
    ABJURACAO = "Abjuração"
    ADIVINHACAO = "Adivinhação"
    CONJURACAO = "Conjuração"
    ENCANTAMENTO = "Encantamento"
    EVOCACAO = "Evocação"
    ILUSAO = "Ilusão"
    NECROMANCIA = "Necromancia"
    TRANSMUTACAO = "Transmutação"

class TipoConjuracao(Enum):
    """Tipos de conjuração"""
    ACAO = "Ação"
    ACAO_BONUS = "Ação Bônus"
    REACAO = "Reação"
    MINUTO = "1 Minuto"
    DEZ_MINUTOS = "10 Minutos"
    HORA = "1 Hora"

@dataclass
class Magia:
    """Classe de magia"""
    id: str = field(default_factory=lambda: generate_id("magia"))
    nome: str = ""
    nivel: int = 0
    escola: EscolaMagia = EscolaMagia.EVOCACAO
    tempo_conjuracao: str = "1 ação"
    alcance: str = "Pessoal"
    componentes: str = "V, S"
    material: str = ""
    duracao: str = "Instantânea"
    ritual: bool = False
    concentracao: bool = False
    descricao: str = ""
    em_niveis_superiores: str = ""
    classes: List[str] = field(default_factory=list)
    tags: List[str] = field(default_factory=list)
    
    # Metadados
    data_criacao: str = field(default_factory=lambda: datetime.now().isoformat())
    
    def to_dict(self) -> Dict[str, Any]:
        """Converte magia para dicionário"""
        data = asdict(self)
        data['escola'] = self.escola.value
        return data
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Magia':
        """Cria magia a partir de dicionário"""
        if 'escola' in data and isinstance(data['escola'], str):
            for escola in EscolaMagia:
                if escola.value == data['escola']:
                    data['escola'] = escola
                    break
        return cls(**data)

class Grimorio:
    """Grimório de magias de um personagem"""
    
    def __init__(self, personagem_id: str):
        self.personagem_id = personagem_id
        self.magias_conhecidas: Dict[str, Magia] = {}
        self.magias_preparadas: Dict[str, bool] = {}
        self.espacos_magia: Dict[int, int] = {
            0: 0,  # Truques (ilimitados)
            1: 0,  # 1º nível
            2: 0,  # 2º nível
            3: 0,  # 3º nível
            4: 0,  # 4º nível
            5: 0,  # 5º nível
            6: 0,  # 6º nível
            7: 0,  # 7º nível
            8: 0,  # 8º nível
            9: 0   # 9º nível
        }
        self.espacos_usados: Dict[int, int] = {nivel: 0 for nivel in range(10)}
        
    def adicionar_magia(self, magia: Magia):
        """Adiciona uma magia ao grimório"""
        self.magias_conhecidas[magia.id] = magia
        self.magias_preparadas[magia.id] = False
    
    def preparar_magia(self, magia_id: str, preparar: bool = True):
        """Prepara ou desprepara uma magia"""
        if magia_id in self.magias_conhecidas:
            self.magias_preparadas[magia_id] = preparar
    
    def conjurar_magia(self, magia_id: str) -> bool:
        """Tenta conjurar uma magia, consumindo espaço se necessário"""
        magia = self.magias_conhecidas.get(magia_id)
        if not magia or not self.magias_preparadas.get(magia_id, False):
            return False
        
        # Verifica se tem espaço de magia disponível
        if magia.nivel > 0:
            if self.espacos_usados[magia.nivel] >= self.espacos_magia[magia.nivel]:
                return False
            self.espacos_usados[magia.nivel] += 1
        
        logger.log(f"Magia conjurada: {magia.nome} (Nível {magia.nivel})")
        return True
    
    def descansar(self):
        """Recupera espaços de magia usados"""
        self.espacos_usados = {nivel: 0 for nivel in range(10)}
        logger.log("Descanso concluído - Espaços de magia recuperados")
    
    def to_dict(self) -> Dict[str, Any]:
        """Converte grimório para dicionário"""
        return {
            'personagem_id': self.personagem_id,
            'magias_conhecidas': {k: v.to_dict() for k, v in self.magias_conhecidas.items()},
            'magias_preparadas': self.magias_preparadas,
            'espacos_magia': self.espacos_magia,
            'espacos_usados': self.espacos_usados
        }

class BancoMagias:
    """Banco de dados de magias"""
    
    def __init__(self, data_dir: str = "saves/magias"):
        self.data_dir = data_dir
        self.magias: Dict[str, Magia] = {}
        self.carregar_magias()
    
    def carregar_magias(self):
        """Carrega magias do diretório"""
        self.magias = {}
        
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir, exist_ok=True)
            # Carrega magias padrão se existir
            self.carregar_magias_padrao()
            return
        
        for filename in os.listdir(self.data_dir):
            if filename.endswith('.json'):
                filepath = os.path.join(self.data_dir, filename)
                try:
                    with open(filepath, 'r', encoding='utf-8') as f:
                        data = json.load(f)
                        magia = Magia.from_dict(data)
                        self.magias[magia.id] = magia
                except Exception as e:
                    logger.log(f"Erro ao carregar {filename}: {e}", "ERROR")
    
    def carregar_magias_padrao(self):
        """Carrega magias padrão do sistema"""
        magias_padrao = [
            Magia(
                nome="Bola de Fogo",
                nivel=3,
                escola=EscolaMagia.EVOCACAO,
                tempo_conjuracao="1 ação",
                alcance="150 pés",
                componentes="V, S, M (uma pitada de enxofre)",
                duracao="Instantânea",
                descricao="Uma esfera flamejante voa até um ponto à sua escolha...",
                classes=["Mago", "Feiticeiro", "Bruxo"]
            ),
            Magia(
                nome="Cura de Ferimentos",
                nivel=1,
                escola=EscolaMagia.EVOCACAO,
                tempo_conjuracao="1 ação",
                alcance="Toque",
                componentes="V, S",
                duracao="Instantânea",
                descricao="Uma criatura que você tocar recupera pontos de vida...",
                classes=["Clérigo", "Druida", "Paladino", "Bardo"]
            )
        ]
        
        for magia in magias_padrao:
            self.magias[magia.id] = magia
            self.salvar_magia(magia)
    
    def salvar_magia(self, magia: Magia):
        """Salva magia em arquivo"""
        try:
            filepath = os.path.join(self.data_dir, f"{magia.id}.json")
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(magia.to_dict(), f, indent=4, ensure_ascii=False)
            return True
        except Exception as e:
            logger.log(f"Erro ao salvar magia: {e}", "ERROR")
            return False
    
    def buscar_magias(self, **filtros) -> List[Magia]:
        """Busca magias com filtros"""
        resultados = []
        
        for magia in self.magias.values():
            match = True
            
            for filtro, valor in filtros.items():
                if hasattr(magia, filtro):
                    attr_value = getattr(magia, filtro)
                    
                    if isinstance(attr_value, list):
                        if valor not in attr_value:
                            match = False
                            break
                    elif attr_value != valor:
                        match = False
                        break
            
            if match:
                resultados.append(magia)
        
        return resultados

# Instância global do banco de magias
banco_magias = BancoMagias()