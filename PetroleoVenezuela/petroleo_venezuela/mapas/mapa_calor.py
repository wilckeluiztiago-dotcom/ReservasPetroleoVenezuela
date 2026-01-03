# petroleo_venezuela/mapas/mapa_calor.py
import matplotlib.pyplot as plt
import numpy as np
from .base_venezuela import MapaBase

class MapaCalorReservas:
    
    def gerar_heatmap(self, caminho_saida):
        venezuela = MapaBase.carregar_venezuela()
        if venezuela.empty: return

        fig, ax = plt.subplots(figsize=(12, 10))
        
        # Plotar o contorno do país
        venezuela.plot(ax=ax, color='white', edgecolor='black', alpha=0.9, zorder=1)
        
        # Criar dados de densidade (simulados baseados nas bacias)
        x = np.linspace(-74, -60, 200)
        y = np.linspace(0, 13, 200)
        X, Y = np.meshgrid(x, y)
        
        # Função Gaussiana (Orinoco é muito denso, Maracaibo denso)
        def gaussian(x, y, x0, y0, sigma_x, sigma_y, amp):
            return amp * np.exp(-((x - x0)**2 / (2 * sigma_x**2) + (y - y0)**2 / (2 * sigma_y**2)))

        # Densidade de reservas (arbitrário para visualização)
        Z = gaussian(X, Y, -64.5, 8.5, 2.0, 0.5, 100) + gaussian(X, Y, -71.5, 9.8, 0.8, 0.8, 40)
        
        # Mascara para não plotar fora da área geral (opcional, aqui plotamos box geral)
        
        # Plotar Heatmap (contourf)
        c = ax.contourf(X, Y, Z, cmap='hot_r', alpha=0.6, levels=20, zorder=0)
        
        # Legendas e Detalhes
        MapaBase.configurar_plot(ax, 'Mapa de Calor: Densidade de Reservas de Petróleo')
        
        # Barra de cores
        cbar = plt.colorbar(c, ax=ax, shrink=0.5, label='Densidade Relativa de Hidrocarbonetos')
        
        plt.savefig(caminho_saida, dpi=300)
        plt.close()
        print(f"Heatmap gerado: {caminho_saida}")
