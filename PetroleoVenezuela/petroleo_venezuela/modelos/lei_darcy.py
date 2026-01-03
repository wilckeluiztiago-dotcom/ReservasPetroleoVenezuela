# petroleo_venezuela/modelos/lei_darcy.py
class LeiDeDarcy:
    """
    Implementação da Lei de Darcy para fluxo em meios porosos.
    Fundamental para engenharia de reservatórios.
    """
    
    @staticmethod
    def fluxo_linear(k, A, mu, dp, L):
        """
        Calcula a vazão q para fluxo linear incompressível.
        q = - (k * A / mu) * (dp / L)
        
        Parâmetros:
        k: Permeabilidade (Darcy)
        A: Área da seção transversal (cm2)
        mu: Viscosidade (cP)
        dp: Diferencial de pressão (atm)
        L: Comprimento (cm)
        
        Retorno:
        q: Vazão (cc/s)
        """
        if L == 0: raise ValueError("Comprimento L não pode ser zero.")
        q = (k * A / mu) * (dp / L)
        return q

    @staticmethod
    def fluxo_radial(k, h, pe, pw, mu, re, rw):
        """
        Calcula a vazão para fluxo radial (poço).
        q = (2 * pi * k * h * (pe - pw)) / (mu * ln(re/rw))
        
        Parâmetros:
        k: Permeabilidade (Darcy)
        h: Espessura da zona produtora (cm)
        pe: Pressão estática/borda (atm)
        pw: Pressão de fundo fluente (atm)
        mu: Viscosidade (cP)
        re: Raio de drenagem (cm)
        rw: Raio do poço (cm)
        
        Retorno:
        q: Vazão (cc/s)
        """
        import math
        if re <= rw: raise ValueError("Raio de drenagem deve ser maior que raio do poço.")
        
        numerador = 2 * math.pi * k * h * (pe - pw)
        denominador = mu * math.log(re / rw)
        
        q = numerador / denominador
        return q
