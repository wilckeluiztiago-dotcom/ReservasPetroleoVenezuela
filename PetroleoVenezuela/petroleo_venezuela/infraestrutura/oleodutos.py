# petroleo_venezuela/infraestrutura/oleodutos.py
from shapely.geometry import LineString

class Oleodutos:
    """
    Mapeamento simplificado dos principais oleodutos para exportação
    Baseado em mapas de infraestrutura da PDVSA.
    """
    
    @staticmethod
    def get_principais_dutos():
        # Coordenadas aproximadas conectando campos a terminais
        
        # Duto Orinoco -> Puerto La Cruz (Jose Terminal)
        duto_orinoco_jose = {
            "nome": "Oleoduto Orinoco-Jose",
            "rota": LineString([(-64.0, 8.6), (-64.6, 10.1)]),
            "capacidade_bpd": 200000
        }
        
        # Duto Barinas -> El Palito
        duto_barinas_elpalito = {
            "nome": "Oleoduto Barinas-El Palito",
            "rota": LineString([(-70.2, 8.6), (-68.1, 10.5)]),
            "capacidade_bpd": 100000
        }
        
        # Duto Zulia -> Amuay (Ulé-Amuay)
        duto_ule_amuay = {
            "nome": "Oleoduto Ulé-Amuay",
            "rota": LineString([(-71.3, 10.2), (-70.2, 11.7)]),
            "capacidade_bpd": 300000
        }
        
        return [duto_orinoco_jose, duto_barinas_elpalito, duto_ule_amuay]
