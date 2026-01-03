# petroleo_venezuela/geo/estratigrafia.py

class Estratigrafia:
    """
    Modelagem simplificada das camadas estratigráficas.
    """
    
    def __init__(self):
        self.camadas = []
        
    def adicionar_camada(self, nome, era, litologia, porosidade_media, espessura_media):
        self.camadas.append({
            "nome": nome,
            "era": era,
            "litologia": litologia,
            "porosidade": porosidade_media,
            "espessura_m": espessura_media
        })
        
    def get_perfil_tipico_maracaibo(self):
        self.camadas = [] # Reset
        self.adicionar_camada("Formação Misoa", "Eoceno", "Arenito", 0.22, 500)
        self.adicionar_camada("Formação La Luna", "Cretáceo", "Folhelho Calcário", 0.05, 100)
        return self.camadas

    def get_perfil_tipico_orinoco(self):
        self.camadas = []
        self.adicionar_camada("Formação Oficiana", "Mioceno", "Arenito Não Consolidado", 0.30, 100)
        self.adicionar_camada("Embasamento Ígneo", "Pré-Cambriano", "Granito", 0.01, 0)
        return self.camadas
