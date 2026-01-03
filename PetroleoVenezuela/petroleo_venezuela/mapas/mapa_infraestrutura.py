# petroleo_venezuela/mapas/mapa_infraestrutura.py
import matplotlib.pyplot as plt
import geopandas as gpd
from shapely.geometry import Point
from .base_venezuela import MapaBase
from ..infraestrutura.oleodutos import Oleodutos
from ..infraestrutura.refinarias import Refinarias

class MapaInfraestrutura:
    
    def gerar_mapa_infra(self, caminho_saida):
        venezuela = MapaBase.carregar_venezuela()
        fig, ax = plt.subplots(figsize=(12, 10))
        venezuela.plot(ax=ax, color='#e6e6e6', edgecolor='gray')
        
        # Oleodutos
        lista_dutos = Oleodutos.get_principais_dutos()
        dutos_gdf = gpd.GeoDataFrame(lista_dutos, geometry='rota', crs="EPSG:4326")
        dutos_gdf.plot(ax=ax, color='red', linewidth=2, label='Oleodutos')
        
        # Refinarias
        lista_refinarias = Refinarias.get_lista_refinarias()
        pontos_ref = [Point(r['coords']) for r in lista_refinarias]
        ref_gdf = gpd.GeoDataFrame(lista_refinarias, geometry=pontos_ref, crs="EPSG:4326")
        
        ref_gdf.plot(ax=ax, color='black', marker='^', markersize=100, label='Refinarias', zorder=5)
        
        # Legendas
        for x, y, label in zip(ref_gdf.geometry.x, ref_gdf.geometry.y, ref_gdf['nome']):
            ax.text(x + 0.1, y, label, fontsize=8)
            
        MapaBase.configurar_plot(ax, 'Infraestrutura de Petróleo: Dutos e Refinarias')
        plt.savefig(caminho_saida, dpi=300)
        plt.close()
        print(f"Mapa Infraestrutura gerado: {caminho_saida}")
