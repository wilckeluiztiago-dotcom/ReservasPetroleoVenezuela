# petroleo_venezuela/dados/simulador.py
import numpy as np
import pandas as pd

class SimuladorSismico:
    """
    Gera dados sísmicos sintéticos e log de poços para simulação.
    Útil quando dados reais confidenciais não estão disponíveis.
    """
    
    def __init__(self, seed=42):
        np.random.seed(seed)
        
    def gerar_grid_reservatorio(self, nx=100, ny=100, porosidade_media=0.25):
        """Gera um grid 2D de porosidade e permeabilidade."""
        x = np.linspace(0, 10000, nx) # Metros
        y = np.linspace(0, 10000, ny)
        X, Y = np.meshgrid(x, y)
        
        # Simulação estocástica de heterogeneidade (Ruído Perlin simplificado)
        ruido = np.random.normal(0, 0.05, (nx, ny))
        porosidade = porosidade_media + ruido
        porosidade = np.clip(porosidade, 0.05, 0.40) # Limites físicos
        
        # Correlação Permeabilidade-Porosidade (Kozeny-Carman simplificado)
        # K = a * phi^b
        permeabilidade = 1000 * (porosidade ** 3) / ((1 - porosidade) ** 2)
        
        return X, Y, porosidade, permeabilidade

    def gerar_historico_producao(self, anos, pico_ano, volume_total_bi):
        """Gera uma curva de produção histórica sintética baseada em Hubbert + Ruído."""
        t = np.array(anos)
        q_max = volume_total_bi * 1e9
        k = 0.1
        
        producao_teorica = (2 * q_max * np.exp(-k * (t - pico_ano))) / (1 + np.exp(-k * (t - pico_ano)))**2
        
        # Adiciona ruído de volatilidade (greves, problemas operacionais)
        ruido = np.random.normal(0, producao_teorica * 0.1)
        producao_real = producao_teorica + ruido
        producao_real = np.maximum(producao_real, 0)
        
        return producao_real
