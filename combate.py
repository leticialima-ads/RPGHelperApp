"""
Sistema de Combate - Iniciativa, Rodadas e Condições
"""

import json
import os
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, field
from enum import Enum
from datetime import datetime

from utils import generate_id, logger

class Condicao(Enum):
    """Condições de combate D&D 5e"""
    AGARRADO = "Agarrado"
    AMEDRONTADO = "Amedrontado"
    ATORDOADO = "Atordoado"
    CAIDO = "Caído"
    CHARMADO = "Charmado"
    CEGO = "Cego"
    ENVENENADO = "Envenenado"
    ENSURDECIDO = "Ensurdicido"
    EXAUSTAO = "Exaustão"
    INCONSCIENTE = "Inconsciente"
    INVISIVEL = "Invisível"
    PARALISADO = "Paralisado"
    PETRIFICADO = "Petrificado"
    SURDO = "Surdo"

@dataclass
class ParticipanteCombate:
    """Participante de um combate"""
    personagem_id: str
    nome: str
    iniciativa: int = 0
    pontos_vida_atual: int = 0
    pontos_vida_max: int = 0
    classe_armadura: int = 10
    condicoes: List[str] = field(default_factory=list)
    notas: str = ""
    
    def adicionar_condicao(self, condicao: str):
        """Adiciona uma condição"""
        if condicao not in self.condicoes:
            self.condicoes.append(condicao)
    
    def remover_condicao(self, condicao: str):
        """Remove uma condição"""
        if condicao in self.condicoes:
            self.condicoes.remove(condicao)
    
    def aplicar_dano(self, dano: int) -> Dict[str, Any]:
        """Aplica dano ao participante"""
        self.pontos_vida_atual = max(0, self.pontos_vida_atual - dano)
        
        resultado = {
            "dano": dano,
            "pv_restantes": self.pontos_vida_atual,
            "inconsciente": self.pontos_vida_atual <= 0
        }
        
        if self.pontos_vida_atual <= 0:
            self.adicionar_condicao("Inconsciente")
        
        return resultado
    
    def curar(self, cura: int) -> Dict[str, Any]:
        """Cura o participante"""
        pv_antes = self.pontos_vida_atual
        self.pontos_vida_atual = min(self.pontos_vida_max, self.pontos_vida_atual + cura)
        
        # Remove inconsciente se curado acima de 0 PV
        if self.pontos_vida_atual > 0 and "Inconsciente" in self.condicoes:
            self.remover_condicao("Inconsciente")
        
        return {
            "cura": cura,
            "pv_antes": pv_antes,
            "pv_depois": self.pontos_vida_atual
        }

class Combate:
    """Classe que gerencia um combate"""
    
    def __init__(self, nome: str = "Novo Combate"):
        self.id: str = generate_id("combate")
        self.nome: str = nome
        self.participantes: List[ParticipanteCombate] = []
        self.rodada_atual: int = 1
        self.turno_atual: int = 0
        self.em_andamento: bool = False
        self.data_criacao: str = datetime.now().isoformat()
        self.notas: str = ""
    
    def adicionar_participante(self, participante: ParticipanteCombate):
        """Adiciona um participante ao combate"""
        self.participantes.append(participante)
    
    def remover_participante(self, index: int):
        """Remove um participante do combate"""
        if 0 <= index < len(self.participantes):
            self.participantes.pop(index)
    
    def rolar_iniciativa(self):
        """Rola iniciativa para todos os participantes"""
        from dados import roller
        
        for participante in self.participantes:
            if participante.iniciativa == 0:  # Só rola se não tiver iniciativa
                resultado = roller.roll("1d20")
                participante.iniciativa = resultado["total"]
        
        # Ordena participantes por iniciativa (maior primeiro)
        self.participantes.sort(key=lambda p: p.iniciativa, reverse=True)
    
    def iniciar_combate(self):
        """Inicia o combate"""
        self.rolar_iniciativa()
        self.em_andamento = True
        self.rodada_atual = 1
        self.turno_atual = 0
        logger.log(f"Combate iniciado: {self.nome}")
    
    def proximo_turno(self) -> Optional[ParticipanteCombate]:
        """Avança para o próximo turno"""
        if not self.participantes:
            return None
        
        self.turno_atual += 1
        
        # Se passou de todos os participantes, avança rodada
        if self.turno_atual >= len(self.participantes):
            self.turno_atual = 0
            self.rodada_atual += 1
        
        return self.participantes[self.turno_atual]
    
    def get_participante_atual(self) -> Optional[ParticipanteCombate]:
        """Retorna o participante do turno atual"""
        if not self.participantes or self.turno_atual >= len(self.participantes):
            return None
        return self.participantes[self.turno_atual]
    
    def finalizar_combate(self):
        """Finaliza o combate"""
        self.em_andamento = False
        logger.log(f"Combate finalizado: {self.nome}")
    
    def to_dict(self) -> Dict[str, Any]:
        """Converte combate para dicionário"""
        return {
            "id": self.id,
            "nome": self.nome,
            "participantes": [
                {
                    "personagem_id": p.personagem_id,
                    "nome": p.nome,
                    "iniciativa": p.iniciativa,
                    "pontos_vida_atual": p.pontos_vida_atual,
                    "pontos_vida_max": p.pontos_vida_max,
                    "classe_armadura": p.classe_armadura,
                    "condicoes": p.condicoes,
                    "notas": p.notas
                } for p in self.participantes
            ],
            "rodada_atual": self.rodada_atual,
            "turno_atual": self.turno_atual,
            "em_andamento": self.em_andamento,
            "data_criacao": self.data_criacao,
            "notas": self.notas
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Combate':
        """Cria combate a partir de dicionário"""
        combate = cls(data.get("nome", "Novo Combate"))
        combate.id = data.get("id", generate_id("combate"))
        combate.rodada_atual = data.get("rodada_atual", 1)
        combate.turno_atual = data.get("turno_atual", 0)
        combate.em_andamento = data.get("em_andamento", False)
        combate.data_criacao = data.get("data_criacao", datetime.now().isoformat())
        combate.notas = data.get("notas", "")
        
        for p_data in data.get("participantes", []):
            participante = ParticipanteCombate(
                personagem_id=p_data["personagem_id"],
                nome=p_data["nome"],
                iniciativa=p_data["iniciativa"],
                pontos_vida_atual=p_data["pontos_vida_atual"],
                pontos_vida_max=p_data["pontos_vida_max"],
                classe_armadura=p_data["classe_armadura"],
                condicoes=p_data["condicoes"],
                notas=p_data["notas"]
            )
            combate.adicionar_participante(participante)
        
        return combate

class GerenciadorCombates:
    """Gerenciador de combates salvos"""
    
    def __init__(self, save_dir: str = "saves/autosave"):
        self.save_dir = save_dir
        self.combates: Dict[str, Combate] = {}
        self.combate_atual: Optional[Combate] = None
        
        if not os.path.exists(save_dir):
            os.makedirs(save_dir, exist_ok=True)
    
    def criar_combate(self, nome: str = "Novo Combate") -> Combate:
        """Cria um novo combate"""
        combate = Combate(nome)
        self.combates[combate.id] = combate
        self.combate_atual = combate
        return combate
    
    def salvar_combate(self, combate: Combate):
        """Salva um combate em arquivo"""
        try:
            filepath = os.path.join(self.save_dir, f"{combate.id}.json")
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(combate.to_dict(), f, indent=4, ensure_ascii=False)
            return True
        except Exception as e:
            logger.log(f"Erro ao salvar combate: {e}", "ERROR")
            return False
    
    def carregar_combate(self, combate_id: str) -> Optional[Combate]:
        """Carrega um combate do arquivo"""
        filepath = os.path.join(self.save_dir, f"{combate_id}.json")
        
        if not os.path.exists(filepath):
            return None
        
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
                combate = Combate.from_dict(data)
                self.combates[combate.id] = combate
                return combate
        except Exception as e:
            logger.log(f"Erro ao carregar combate: {e}", "ERROR")
            return None
    
    def listar_combates(self) -> List[Dict[str, Any]]:
        """Lista todos os combates salvos"""
        combates = []
        
        for filename in os.listdir(self.save_dir):
            if filename.endswith('.json'):
                combate_id = filename[:-5]  # Remove .json
                combate = self.carregar_combate(combate_id)
                if combate:
                    combates.append({
                        'id': combate.id,
                        'nome': combate.nome,
                        'data_criacao': combate.data_criacao,
                        'participantes': len(combate.participantes)
                    })
        
        return combates

# Instância global do gerenciador de combates
gerenciador_combates = GerenciadorCombates()