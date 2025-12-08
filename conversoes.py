import abc
import dataclasses
import datetime


class ConversaoRegistro:
    """Registro de uma conversão realizada"""
    
    def __str__(self):
        return 

class Conversor():
    """Classe base abstrata para todos os conversores"""
    
    
    def converter(self,valor,de,para):
        """Converte valor de uma unidade para outra"""
        pass
    
    def unidades(self):
        """Retorna lista de unidades"""
        pass

    def tipo(self):
        """Retorna tipo de conversão (temperatura, comprimento, peso)"""
        pass

class ConversorTemperatura(Conversor):
    """Conversor de temperatura"""
    
    PARA_CELSIUS = {
        'C': lambda x: x,
        'K': lambda x: x - 273.15,
        'F': lambda x: (x - 32) * 5/9,
        'RA': lambda x: (x - 491.67) * 5/9,
        'RE': lambda x: x * 5/4,
        'N': lambda x: x * 100/33,
        'DE': lambda x: (100 - x) * 2/3,
        'RO': lambda x: (x - 7.5) * 40/21
    }
    
    DE_CELSIUS = {
        'C': lambda x: x,
        'K': lambda x: x + 273.15,
        'F': lambda x: (x * 9/5) + 32,
        'RA': lambda x: (x + 273.15) * 9/5,
        'RE': lambda x: x * 4/5,
        'N': lambda x: x * 33/100,
        'DE': lambda x: (100 - x) * 3/2,
        'RO': lambda x: x * 21/40 + 7.5
    }
    
    NOMES = {
        'C': 'Celsius (°C)',
        'K': 'Kelvin (K)',
        'F': 'Fahrenheit (°F)',
        'RA': 'Rankine (Ra)',
        'RE': 'Réaumur (°Ré)',
        'N': 'Newton (°N)',
        'DE': 'Delisle (°D)',
        'RO': 'Rømer (°Rø)'
    }
    
    def converter(self,valor,de, para):
        de = de.upper()
        para = para.upper()
        
        if de not in self.PARA_CELSIUS:
            disponiveis = ','.join(self.PARA_CELSIUS.keys())
            raise ValueError(f"Unidade '{de}' inválida. Use: {disponiveis}")
        
        if para not in self.DE_CELSIUS:
            disponiveis = ','.join(self.DE_CELSIUS.keys())
            raise ValueError(f"Unidade '{para}' inválida. Use: {disponiveis}")
        
        # Base de conversão Celsius, depois para unidade desejada 
        celsius = self.PARA_CELSIUS[de](valor)
        resultado = self.DE_CELSIUS[para](celsius)
        
        return resultado
    
    def unidades(self):
        return list(self.PARA_CELSIUS.keys())
    
    def tipo(self):
        return "temperatura"
    
    def info_unidade(self, unidade):
        return self.NOMES.get(unidade.upper(), "Desconhecida")


class ConversorComprimento(Conversor):
    """Conversor de comprimento"""
    
    PARA_METROS = {
        'M': 1.0,
        'KM': 1000.0,
        'HM': 100.0,
        'DAM': 10.0,
        'DM': 0.1,
        'CM': 0.01,
        'MM': 0.001,
        'UM': 1e-6,
        'NM': 1e-9,
        'IN': 0.0254,
        'FT': 0.3048,
        'YD': 0.9144,
        'MI': 1609.344,
        'NMI': 1852.0,
        'LY': 9.461e15,
        'PC': 3.086e16,
        'AU': 1.496e11
    }
    
    NOMES = {
        'M': 'Metro (m)',
        'KM': 'Quilômetro (km)',
        'HM': 'Hectômetro (hm)',
        'DAM': 'Decâmetro (dam)',
        'DM': 'Decímetro (dm)',
        'CM': 'Centímetro (cm)',
        'MM': 'Milímetro (mm)',
        'UM': 'Micrômetro (µm)',
        'NM': 'Nanômetro (nm)',
        'IN': 'Polegada (in)',
        'FT': 'Pé (ft)',
        'YD': 'Jarda (yd)',
        'MI': 'Milha (mi)',
        'NMI': 'Milha náutica (nmi)',
        'LY': 'Ano-luz (ly)',
        'PC': 'Parsec (pc)',
        'AU': 'Unidade Astronômica (au)'
    }
    
    def converter(self,valor,de, para):
        de = de.upper()
        para = para.upper()
        
        if de not in self.PARA_METROS:
            disponiveis = ', '.join(self.PARA_METROS.keys())
            raise ValueError(f"Unidade '{de}' inválida. Use: {disponiveis}")
        
        if para not in self.PARA_METROS:
            disponiveis = ', '.join(self.PARA_METROS.keys())
            raise ValueError(f"Unidade '{para}' inválida. Use: {disponiveis}")
        
        # Base de conversao metros, depois para unidade desejada 
        metros = valor * self.PARA_METROS[de]
        resultado = metros / self.PARA_METROS[para]
        
        return resultado
    
    def unidades(self):
        return list(self.PARA_METROS.keys())
    
    def tipo(self):
        return "comprimento"


class ConversorPeso(Conversor):
    """Conversor de peso/massa"""
    
    PARA_GRAMAS = {
        'G': 1.0,
        'KG': 1000.0,
        'MG': 0.001,
        'T': 1000000.0,
        'LB': 453.592,
        'OZ': 28.3495,
        'ST': 6350.29,
        'TON': 907185.0
    }
    
    NOMES = {
        'G': 'Grama (g)',
        'KG': 'Quilograma (kg)',
        'MG': 'Miligrama (mg)',
        'T': 'Tonelada (t)',
        'LB': 'Libra (lb)',
        'OZ': 'Onça (oz)',
        'ST': 'Stone (st)',
        'TON': 'Tonelada US (ton)'
    }
    
    def converter(self, valor,de,para):
        de = de.upper()
        para = para.upper()
        
        if de not in self.PARA_GRAMAS:
            disponiveis = ', '.join(self.PARA_GRAMAS.keys())
            raise ValueError(f"Unidade '{de}' inválida. Use: {disponiveis}")
        
        if para not in self.PARA_GRAMAS:
            disponiveis = ', '.join(self.PARA_GRAMAS.keys())
            raise ValueError(f"Unidade '{para}' inválida. Use: {disponiveis}")
        
        # Base de conversão gramas, depois para unidade desejada
        gramas = valor * self.PARA_GRAMAS[de]
        resultado = gramas / self.PARA_GRAMAS[para]
        
        return resultado
    
    def unidades(self):
        return list(self.PARA_GRAMAS.keys())
    
    def tipo(self):
        return "peso"