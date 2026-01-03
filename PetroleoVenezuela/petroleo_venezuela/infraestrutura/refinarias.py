# petroleo_venezuela/infraestrutura/refinarias.py

class Refinarias:
    """
    Cadastro das principais refinarias da Venezuela (CRP - Centro de Refinación Paraguaná).
    """
    
    @staticmethod
    def get_lista_refinarias():
        return [
            {
                "nome": "Refinaria de Amuay",
                "complexo": "CRP",
                "capacidade_bpd": 645000,
                "localizacao": "Península de Paraguaná",
                "coords": (-70.2075, 11.7511) 
            },
            {
                "nome": "Refinaria de Cardón",
                "complexo": "CRP",
                "capacidade_bpd": 310000,
                "localizacao": "Península de Paraguaná",
                "coords": (-70.2200, 11.6300)
            },
            {
                "nome": "Refinaria Puerto La Cruz",
                "complexo": "RPLC",
                "capacidade_bpd": 187000,
                "localizacao": "Anzoátegui",
                "coords": (-64.6300, 10.2200)
            },
            {
                "nome": "Refinaria El Palito",
                "complexo": "REP",
                "capacidade_bpd": 146000,
                "localizacao": "Carabobo",
                "coords": (-68.1200, 10.4800)
            }
        ]
