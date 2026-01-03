# petroleo_venezuela/modelos/balanco_material.py

class BalancoMaterial:
    """
    Equação de Balanço de Materiais (MBE - Material Balance Equation).
    Usada para estimar o volume original de óleo in situ (OOIP) e prever performance.
    
    Forma Simplificada: 
    Np [Bt + (Rp - Rsi)Bg] = N [ (Bt - Bti) + (Rsi - Rsi)Bg + m*Bti*(cg*dP)/(1-Sw) + ... ]
    
    Aqui focaremos em reservatórios subsaturados (acima do ponto de bolha).
    """
    
    def __init__(self, Pi, Bti):
        self.Pi = Pi # Pressão inicial (psi)
        self.Bti = Bti # Fator volume formação inicial (bbl/STB)
        
    def estimar_ooip_oleo_subsaturado(self, Np, Bo, Ce, dP):
        """
        Estima N (OOIP) para óleo subsaturado.
        N = Np * Bo / (Bo - Bti + Ce * Bti * dP)
        
        Simplificando com compressibilidade efetiva (Ce):
        N = Np * Bo / (Bti * Ce * dP)
        
        Parâmetros:
        Np: Produção acumulada (STB)
        Bo: Fator volume atual
        Ce: Compressibilidade efetiva (1/psi)
        dP: Queda de pressão (Pi - P_atual)
        """
        if dP == 0: return 0
        
        # Expansão do óleo e rocha
        # N * Bti * Ce * dP = Np * Bo
        
        N = (Np * Bo) / (self.Bti * Ce * dP)
        return N
