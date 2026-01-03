# petroleo_venezuela/geo/bacia_maracaibo.py
from shapely.geometry import Polygon

class BaciaMaracaibo:
    """
    Definição da Bacia do Lago de Maracaibo.
    Conhecida por reservatórios de óleo convencional e grandes campos históricos.
    """
    
    def __init__(self):
        self.nome = "Bacia do Lago de Maracaibo"
        self.tipo_oleo = "Convencional / Leve / Médio"
        
        # Polígono Aproximado (Noroeste da Venezuela)
        self.coordenadas_limite = [
            (-72.5, 9.0),
            (-71.0, 9.0),
            (-70.5, 10.5),
            (-72.0, 11.0),
            (-73.0, 10.5)
        ]
        self.geometria = Polygon(self.coordenadas_limite)
        
    def get_campos_principais(self):
        return [
            {"nome": "Tia Juana", "coords": (-71.3, 10.1), "reservas_bi": 5.0},
            {"nome": "Lagunillas", "coords": (-71.2, 10.0), "reservas_bi": 4.5},
            {"nome": "Bachaquero", "coords": (-71.1, 9.8), "reservas_bi": 3.0},
            {"nome": "Lama", "coords": (-71.6, 9.7), "reservas_bi": 2.5}
        ]
