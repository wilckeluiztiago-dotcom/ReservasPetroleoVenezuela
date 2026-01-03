# petroleo_venezuela/geo/faixa_orinoco.py
from shapely.geometry import Polygon

class FaixaOrinoco:
    """
    Definição da Faixa Petrolífera do Orinoco (FPO).
    Maior acumulação de óleo extra-pesado do mundo.
    Dividida em 4 blocos principais: Boyacá, Junín, Ayacucho, Carabobo.
    """
    
    def __init__(self):
        self.nome = "Faixa Petrolífera do Orinoco"
        self.tipo_oleo = "Extra-Pesado (8-10 API)"
        
        # Coordenadas aproximadas (Retângulo alongado Norte do Rio Orinoco)
        self.coordenadas_limite = [
            (-67.0, 7.5),  # Sudoeste
            (-62.0, 8.0),  # Sudeste
            (-62.0, 9.5),  # Nordeste
            (-67.0, 9.0)   # Noroeste
        ]
        self.geometria = Polygon(self.coordenadas_limite)
        
    def get_divisoes(self):
        """Retorna os blocos aproximados."""
        return [
            {"nome": "Boyacá", "coords_centro": (-66.0, 8.5)},
            {"nome": "Junín", "coords_centro": (-65.0, 8.5)},
            {"nome": "Ayacucho", "coords_centro": (-64.0, 8.6)},
            {"nome": "Carabobo", "coords_centro": (-63.0, 8.7)}
        ]
