"""
Sistema de Rolagem de Dados
"""

import random
import re
from typing import List, Tuple, Dict, Any
from utils import logger

class DiceSystem:
    """Sistema de rolagem de dados"""
    
    DICE_TYPES = [4, 6, 8, 10, 12, 20, 100]
    
    @staticmethod
    def roll(dice: str) -> Dict[str, Any]:
        """
        Rola dados no formato 'XdY+Z' ou 'XdY-Z'
        Exemplo: '2d20+5', '1d6-1', '3d8'
        """
        try:
            # Parse da string do dado
            dice = dice.lower().replace(" ", "")
            
            # Verifica se é vantagem/desvantagem
            if dice in ["vantagem", "desvantagem"]:
                return DiceSystem.roll_advantage(dice == "vantagem")
            
            # Padrão regex para detectar formato de dado
            pattern = r'(\d*)d(\d+)([+-]\d+)?'
            match = re.match(pattern, dice)
            
            if not match:
                raise ValueError(f"Formato de dado inválido: {dice}")
            
            num_dice = int(match.group(1)) if match.group(1) else 1
            dice_type = int(match.group(2))
            modifier = int(match.group(3)) if match.group(3) else 0
            
            # Valida tipo de dado
            if dice_type not in DiceSystem.DICE_TYPES:
                logger.log(f"Tipo de dado inválido: d{dice_type}", "WARNING")
            
            # Rola os dados
            rolls = [random.randint(1, dice_type) for _ in range(num_dice)]
            total = sum(rolls) + modifier
            
            result = {
                "dice": dice,
                "rolls": rolls,
                "modifier": modifier,
                "total": total,
                "is_critical": False,
                "is_fumble": False
            }
            
            # Verifica crítico/fumble para d20
            if dice_type == 20 and num_dice == 1:
                result["is_critical"] = rolls[0] == 20
                result["is_fumble"] = rolls[0] == 1
            
            logger.log(f"Rolagem: {dice} = {rolls} {'+' if modifier >= 0 else ''}{modifier} = {total}")
            return result
            
        except Exception as e:
            logger.log(f"Erro na rolagem de dados: {e}", "ERROR")
            raise
    
    @staticmethod
    def roll_advantage(advantage: bool = True) -> Dict[str, Any]:
        """Rola com vantagem ou desvantagem (2d20 mantém maior/menor)"""
        rolls = [random.randint(1, 20) for _ in range(2)]
        
        if advantage:
            total = max(rolls)
            keep = "maior"
        else:
            total = min(rolls)
            keep = "menor"
        
        result = {
            "dice": "vantagem" if advantage else "desvantagem",
            "rolls": rolls,
            "kept_roll": total,
            "total": total,
            "is_critical": total == 20,
            "is_fumble": total == 1,
            "advantage": advantage
        }
        
        logger.log(f"Rolagem com {'vantagem' if advantage else 'desvantagem'}: {rolls} -> {keep} = {total}")
        return result
    
    @staticmethod
    def roll_multiple(dice_list: List[str]) -> List[Dict[str, Any]]:
        """Rola múltiplos dados de uma vez"""
        return [DiceSystem.roll(dice) for dice in dice_list]
    
    @staticmethod
    def get_dice_stats(dice_type: int, num_rolls: int = 1000) -> Dict[str, Any]:
        """Calcula estatísticas para um tipo de dado"""
        rolls = [random.randint(1, dice_type) for _ in range(num_rolls)]
        
        return {
            "dice_type": dice_type,
            "num_rolls": num_rolls,
            "average": sum(rolls) / num_rolls,
            "min": min(rolls),
            "max": max(rolls),
            "distribution": {i: rolls.count(i) for i in range(1, dice_type + 1)}
        }

class DiceRoller:
    """Classe para gerenciar rolagens de dados com histórico"""
    
    def __init__(self):
        self.history = []
        self.max_history = 100
        
    def roll(self, dice: str) -> Dict[str, Any]:
        """Rola dados e armazena no histórico"""
        result = DiceSystem.roll(dice)
        self.history.append({
            "timestamp": datetime.now().isoformat(),
            "result": result
        })
        
        # Limita histórico
        if len(self.history) > self.max_history:
            self.history = self.history[-self.max_history:]
        
        return result
    
    def get_history(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Retorna o histórico de rolagens"""
        return self.history[-limit:] if self.history else []
    
    def clear_history(self):
        """Limpa o histórico de rolagens"""
        self.history.clear()

# Instância global do roller
roller = DiceRoller()