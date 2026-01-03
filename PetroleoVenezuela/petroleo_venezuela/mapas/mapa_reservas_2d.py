# petroleo_venezuela/mapas/mapa_reservas_2d.py
import matplotlib.pyplot as plt
from .base_venezuela import MapaBase
from ..geo.bacia_maracaibo import BaciaMaracaibo
from ..geo.faixa_orinoco import FaixaOrinoco
import geopandas as gpd

class MapaReservas2D:
    
    def gerar_mapa_completo(self, caminho_saida):
        # 1. Base
        venezuela = MapaBase.carregar_venezuela()
        if venezuela.empty: return
        
        fig, ax = plt.subplots(figsize=(12, 10))
        venezuela.plot(ax=ax, color='#f4f4f4', edgecolor='black')
        
        # 2. Dados Geológicos
        maracaibo = BaciaMaracaibo()
        orinoco = FaixaOrinoco()
        
        # Criar GeoDataFrame das Reservas
        reservas_df = gpd.GeoDataFrame(
            {'nome': [orinoco.nome, maracaibo.nome],
             'tipo': [orinoco.tipo_oleo, maracaibo.tipo_oleo]},
            geometry=[orinoco.geometria, maracaibo.geometria],
            crs="EPSG:4326"
        )
        
        # Plotar Reservas
        reservas_df.plot(ax=ax, column='tipo', legend=True, 
                         cmap='Set1', alpha=0.6, edgecolor='k')
        
        # Anotações
        for x, y, label in zip(reservas_df.geometry.centroid.x, reservas_df.geometry.centroid.y, reservas_df.nome):
            ax.text(x, y, label, fontsize=9, ha='center', weight='bold')

        MapaBase.configurar_plot(ax, 'Venezuela: Principais Bacias Petrolíferas')
        plt.savefig(caminho_saida, dpi=300)
        plt.close()
        print(f"Mapa gerado: {caminho_saida}")
