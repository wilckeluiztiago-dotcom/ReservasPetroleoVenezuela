# petroleo_venezuela/modelos/declinio_arps.py
import numpy as np

class DeclinioArps:
    """
    Modelos de Curva de Declínio de Arps.
    Padrão da indústria para prever produção futura.
    """
    
    @staticmethod
    def exponencial(qi, di, t):
        """
        Declínio Exponencial (b = 0)
        q(t) = qi * exp(-di * t)
        """
        return qi * np.exp(-di * t)
    
    @staticmethod
    def hiperbolico(qi, di, b, t):
        """
        Declínio Hiperbólico (0 < b < 1)
        q(t) = qi / (1 + b * di * t)^(1/b)
        """
        if b == 0: return DeclinioArps.exponencial(qi, di, t)
        return qi / ((1 + b * di * t)**(1/b))
    
    @staticmethod
    def harmonico(qi, di, t):
        """
        Declínio Harmônico (b = 1)
        q(t) = qi / (1 + di * t)
        """
        return qi / (1 + di * t)

    @staticmethod
    def ajustar_curva(tempos, producoes):
        """
        Tenta ajustar os parâmetros Arps aos dados reais.
        Retorna (qi, di, b)
        """
        from scipy.optimize import curve_fit
        
        # Tenta ajuste hiperbólico geral
        def func_fit(t, qi, di, b):
            return DeclinioArps.hiperbolico(qi, di, b, t)
        
        try:
            # Chute inicial sensato
            p0 = [max(producoes), 0.1, 0.5]
            params, cov = curve_fit(func_fit, tempos, producoes, p0=p0, bounds=([0, 0, 0], [np.inf, 2.0, 1.0]))
            return params
        except:
            return None
