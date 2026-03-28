"""
Sistema de Gerenciamento de Personagens
"""

import json
import os
from datetime import datetime
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, asdict, field
from enum import Enum

from utils import generate_id, logger

class Alinhamento(Enum):
    """Alinhamentos de personagem"""
    LB = "Leal e Bom"
    LN = "Leal e Neutro"
    LM = "Leal e Mau"
    NB = "Neutro e Bom"
    N = "Neutro"
    NM = "Neutro e Mau"
    CB = "Caótico e Bom"
    CN = "Caótico e Neutro"
    CM = "Caótico e Mau"

class Classe(Enum):
    """Classes de personagem D&D 5e"""
    BARBARO = "Bárbaro"
    BRUXO = "Bruxo"
    CLERIGO = "Clérigo"
    DRUIDA = "Druida"
    FEITICEIRO = "Feiticeiro"
    GUERREIRO = "Guerreiro"
    LADINO = "Ladino"
    MAGO = "Mago"
    MONGE = "Monge"
    PALADINO = "Paladino"
    PATRULHEIRO = "Patrulheiro"
    BARDO = "Bardo"

@dataclass
class Atributos:
    """Atributos do personagem"""
    forca: int = 10
    destreza: int = 10
    constituicao: int = 10
    inteligencia: int = 10
    sabedoria: int = 10
    carisma: int = 10
    
    def get_modificador(self, atributo: str) -> int:
        """Calcula o modificador do atributo"""
        valor = getattr(self, atributo.lower(), 10)
        return (valor - 10) // 2
    
    def to_dict(self) -> Dict[str, int]:
        return asdict(self)

@dataclass
class Defesas:
    """Defesas do personagem"""
    armadura: int = 10
    pontos_vida_max: int = 10
    pontos_vida_atual: int = 10
    pontos_vida_temporarios: int = 0
    classe_armadura: int = 10
    
    def get_pv_total(self) -> int:
        """Retorna pontos de vida totais"""
        return self.pontos_vida_atual + self.pontos_vida_temporarios
    
    def tomar_dano(self, dano: int) -> Dict[str, Any]:
        """Aplica dano ao personagem"""
        resultado = {
            "dano_sofrido": dano,
            "pv_antes": self.get_pv_total(),
            "pv_temporarios_antes": self.pontos_vida_temporarios
        }
        
        # Primeiro reduz PV temporários
        if self.pontos_vida_temporarios > 0:
            if dano <= self.pontos_vida_temporarios:
                self.pontos_vida_temporarios -= dano
                dano = 0
            else:
                dano -= self.pontos_vida_temporarios
                self.pontos_vida_temporarios = 0
        
        # Reduz PV atuais
        if dano > 0:
            self.pontos_vida_atual = max(0, self.pontos_vida_atual - dano)
        
        resultado.update({
            "pv_depois": self.get_pv_total(),
            "pv_temporarios_depois": self.pontos_vida_temporarios,
            "inconsciente": self.pontos_vida_atual <= 0
        })
        
        return resultado

@dataclass
class Personagem:
    """Classe principal de personagem"""
    # Identificação
    id: str = field(default_factory=lambda: generate_id("personagem"))
    nome: str = "Novo Personagem"
    jogador: str = ""
    raca: str = "Humano"
    classe: Classe = Classe.GUERREIRO
    nivel: int = 1
    alinhamento: Alinhamento = Alinhamento.N
    
    # Atributos e Defesas
    atributos: Atributos = field(default_factory=Atributos)
    defesas: Defesas = field(default_factory=Defesas)
    
    # Habilidades
    pericias: List[str] = field(default_factory=list)
    talentos: List[str] = field(default_factory=list)
    idiomas: List[str] = field(default_factory=lambda: ["Comum"])
    
    # Equipamento
    equipamento: List[str] = field(default_factory=list)
    tesouro: str = ""
    
    # Anotações
    historia: str = ""
    aparencia: str = ""
    notas: str = ""
    
    # Metadados
    data_criacao: str = field(default_factory=lambda: datetime.now().isoformat())
    data_modificacao: str = field(default_factory=lambda: datetime.now().isoformat())
    
    def to_dict(self) -> Dict[str, Any]:
        """Converte personagem para dicionário"""
        data = asdict(self)
        data['classe'] = self.classe.value
        data['alinhamento'] = self.alinhamento.value
        data['atributos'] = self.atributos.to_dict()
        return data
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Personagem':
        """Cria personagem a partir de dicionário"""
        # Converte string para Enum
        if 'classe' in data and isinstance(data['classe'], str):
            for classe in Classe:
                if classe.value == data['classe']:
                    data['classe'] = classe
                    break
        
        if 'alinhamento' in data and isinstance(data['alinhamento'], str):
            for alinhamento in Alinhamento:
                if alinhamento.value == data['alinhamento']:
                    data['alinhamento'] = alinhamento
                    break
        
        # Cria objetos nested
        if 'atributos' in data and isinstance(data['atributos'], dict):
            data['atributos'] = Atributos(**data['atributos'])
        
        if 'defesas' in data and isinstance(data['defesas'], dict):
            data['defesas'] = Defesas(**data['defesas'])
        
        return cls(**data)

class GerenciadorPersonagens:
    """Gerenciador de personagens"""
    
    def __init__(self, save_dir: str = "saves/personagens"):
        self.save_dir = save_dir
        self.personagens = {}
        self.carregar_personagens()
    
    def criar_personagem(self, dados: Dict[str, Any]) -> Personagem:
        """Cria um novo personagem"""
        personagem = Personagem.from_dict(dados)
        self.personagens[personagem.id] = personagem
        self.salvar_personagem(personagem)
        logger.log(f"Personagem criado: {personagem.nome} (ID: {personagem.id})")
        return personagem
    
    def salvar_personagem(self, personagem: Personagem):
        """Salva personagem em arquivo"""
        try:
            # Atualiza data de modificação
            personagem.data_modificacao = datetime.now().isoformat()
            
            filepath = os.path.join(self.save_dir, f"{personagem.id}.json")
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(personagem.to_dict(), f, indent=4, ensure_ascii=False)
            return True
        except Exception as e:
            logger.log(f"Erro ao salvar personagem: {e}", "ERROR")
            return False
    
    def carregar_personagens(self):
        """Carrega todos os personagens salvos"""
        self.personagens = {}
        
        if not os.path.exists(self.save_dir):
            os.makedirs(self.save_dir, exist_ok=True)
            return
        
        for filename in os.listdir(self.save_dir):
            if filename.endswith('.json'):
                filepath = os.path.join(self.save_dir, filename)
                try:
                    with open(filepath, 'r', encoding='utf-8') as f:
                        data = json.load(f)
                        personagem = Personagem.from_dict(data)
                        self.personagens[personagem.id] = personagem
                except Exception as e:
                    logger.log(f"Erro ao carregar {filename}: {e}", "ERROR")
        
        logger.log(f"Carregados {len(self.personagens)} personagens")
    
    def listar_personagens(self) -> List[Dict[str, Any]]:
        """Lista todos os personagens com informações básicas"""
        lista = []
        for personagem in self.personagens.values():
            lista.append({
                'id': personagem.id,
                'nome': personagem.nome,
                'classe': personagem.classe.value,
                'nivel': personagem.nivel,
                'pv': personagem.defesas.get_pv_total()
            })
        return lista
    
    def buscar_personagem(self, personagem_id: str) -> Optional[Personagem]:
        """Busca personagem por ID"""
        return self.personagens.get(personagem_id)
    
    def deletar_personagem(self, personagem_id: str) -> bool:
        """Deleta um personagem"""
        personagem = self.personagens.pop(personagem_id, None)
        if personagem:
            filepath = os.path.join(self.save_dir, f"{personagem_id}.json")
            if os.path.exists(filepath):
                os.remove(filepath)
            logger.log(f"Personagem deletado: {personagem.nome}")
            return True
        return False

# Instância global do gerenciador
gerenciador_personagens = GerenciadorPersonagens()