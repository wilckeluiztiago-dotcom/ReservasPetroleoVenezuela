# petroleo_venezuela/mapas/visualizacao_3d.py
import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d import Axes3D

class Visualizacao3D:
    
    def gerar_cubo_reservas(self, caminho_saida):
        """Gera a visualização 3D das reservas (Estilo Volumétrico)."""
        
        fig = plt.figure(figsize=(14, 10))
        ax = fig.add_subplot(111, projection='3d')
        
        x = np.linspace(-74, -60, 100)
        y = np.linspace(0, 13, 100)
        X, Y = np.meshgrid(x, y)
        
        # Função Gaussiana para representar volume
        def gaussian(x, y, x0, y0, sigma_x, sigma_y, amp):
            return amp * np.exp(-((x - x0)**2 / (2 * sigma_x**2) + (y - y0)**2 / (2 * sigma_y**2)))

        # Orinoco (Grande volume)
        Z_orinoco = gaussian(X, Y, -64.5, 8.5, 2.0, 0.5, 270)
        # Maracaibo (Menor)
        Z_maracaibo = gaussian(X, Y, -71.5, 9.8, 0.8, 0.8, 30)
        
        Z = Z_orinoco + Z_maracaibo
        
        surf = ax.plot_surface(X, Y, Z, cmap='terrain', edgecolor='none', alpha=0.9)
        
        ax.set_title('Modelo 3D de Reservas de Petróleo (Volume Estimado)', fontsize=14)
        ax.set_xlabel('Longitude')
        ax.set_ylabel('Latitude')
        ax.set_zlabel('Bilhões de Barris')
        
        ax.text(-65, 8.5, 300, "F. Orinoco", color='black', weight='bold')
        ax.text(-72, 10, 50, "Maracaibo", color='black', weight='bold')
        
        plt.savefig(caminho_saida, dpi=300)
        plt.close()
        print(f"Viz 3D gerada: {caminho_saida}")
