# petroleo_venezuela/mapas/base_venezuela.py
import geopandas as gpd
import matplotlib.pyplot as plt

class MapaBase:
    """
    Classe utilitária para carregar o mapa base da Venezuela.
    """
    
    @staticmethod
    def carregar_venezuela():
        """Carrega o GeoDataFrame da Venezuela."""
        try:
            url_mundo = "https://naturalearth.s3.amazonaws.com/110m_cultural/ne_110m_admin_0_countries.zip"
            mundo = gpd.read_file(url_mundo)
            venezuela = mundo[mundo['NAME'] == "Venezuela"]
            return venezuela
        except Exception as e:
            print(f"Erro ao carregar mapa base: {e}")
            return gpd.GeoDataFrame() # Retorna vazio em erro

    @staticmethod
    def configurar_plot(ax, titulo):
        ax.set_title(titulo, fontsize=14, fontweight='bold')
        ax.set_xlabel('Longitude')
        ax.set_ylabel('Latitude')
        ax.grid(True, linestyle='--', alpha=0.5)
