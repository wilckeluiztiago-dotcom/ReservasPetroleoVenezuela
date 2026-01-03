import geopandas as gpd
import matplotlib.pyplot as plt
from shapely.geometry import Polygon, Point
# import contextily as ctx (Removido para compatibilidade)

# Configuração para mapas em Português
print("Iniciando geração do mapa de reservas...")

try:
    # 1. Obter mapa base do mundo (URL direto para Natural Earth)
    # URL do shapefile de países (resolução 110m)
    url_mundo = "https://naturalearth.s3.amazonaws.com/110m_cultural/ne_110m_admin_0_countries.zip"
    mundo = gpd.read_file(url_mundo)
    venezuela = mundo[mundo['NAME'] == "Venezuela"]

    if venezuela.empty:
        print("Erro: Venezuela não encontrada no dataset padrão.")
        exit()

    # 2. Definir Geometrias Aproximadas das Reservas (Baseadas em descrições geográficas)

    # Faixa do Orinoco (Aprox: Norte do Rio Orinoco, Centro-Leste)
    # Coordenadas aproximadas (lon, lat)
    # Retângulo alongado
    orinoco_coords = [
        (-67.0, 7.5),  # Sudoeste
        (-62.0, 8.0),  # Sudeste
        (-62.0, 9.5),  # Nordeste
        (-67.0, 9.0)   # Noroeste
    ]
    faixa_orinoco = Polygon(orinoco_coords)

    # Bacia de Maracaibo (Aprox: Noroeste, ao redor do Lago Maracaibo)
    maracaibo_coords = [
        (-72.5, 9.0),
        (-71.0, 9.0),
        (-70.5, 10.5),
        (-72.0, 11.0),
        (-73.0, 10.5)
    ]
    bacia_maracaibo = Polygon(maracaibo_coords)

    # Criar GeoDataFrame das Reservas
    reservas_df = gpd.GeoDataFrame(
        {'nome': ['Faixa Petrolífera do Orinoco', 'Bacia do Lago de Maracaibo'],
         'tipo': ['Óleo Pesado/Extra-Pesado', 'Óleo Convencional'],
         'reservas_estimadas_bi': [270, 30]}, # Estimativa aproximada da distribuição
        geometry=[faixa_orinoco, bacia_maracaibo],
        crs="EPSG:4326"
    )

    # 3. Plotagem
    fig, ax = plt.subplots(figsize=(12, 10))
    
    # Plotar o país base
    venezuela.plot(ax=ax, color='lightgrey', edgecolor='black', alpha=0.5)
    
    # Plotar as reservas
    reservas_df.plot(ax=ax, column='tipo', legend=True, 
                     cmap='Set1', alpha=0.7, edgecolor='k')

    # Adicionar anotações
    for x, y, label in zip(reservas_df.geometry.centroid.x, reservas_df.geometry.centroid.y, reservas_df.nome):
        ax.text(x, y, label, fontsize=10, ha='center', weight='bold')

    plt.title('Mapa das Principais Reservas de Petróleo da Venezuela\nAutor: Luiz Tiago Wilcke', fontsize=15)
    plt.xlabel('Longitude')
    plt.ylabel('Latitude')
    
    # Salvar
    plt.savefig('mapa_reservas_venezuela.png', dpi=300)
    print("Mapa 'mapa_reservas_venezuela.png' gerado com sucesso!")

except Exception as e:
    print(f"Erro ao gerar mapa: {e}")
    # Fallback caso não tenha geopandas ou erro de dataset
    print("Tentando instalar geopandas se necessário...")
