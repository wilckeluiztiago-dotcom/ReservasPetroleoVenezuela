import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d import Axes3D

print("Iniciando visualização 3D das reservas...")

# Criação de dados simulados para a superfície (Topografia simplificada da Venezuela)
# Grid
x = np.linspace(-74, -60, 100) # Longitude
y = np.linspace(0, 13, 100)    # Latitude
X, Y = np.meshgrid(x, y)

# Função zero base (nível do mar/terra plana para simplificação)
Z = np.zeros_like(X)

# Adicionar "montanhas" de petróleo (representação volumétrica abstrata)

# 1. Faixa do Orinoco (Grande, larga, no centro-leste)
# Gaussiana centrada em (-64.5, 8.5)
def gaussian(x, y, x0, y0, sigma_x, sigma_y, amplitude):
    return amplitude * np.exp(-((x - x0)**2 / (2 * sigma_x**2) + (y - y0)**2 / (2 * sigma_y**2)))

Z_orinoco = gaussian(X, Y, -64.5, 8.5, 2.0, 0.5, 270) # Amplitude proporcional a 270 BI barris

# 2. Maracaibo (Menor, noroeste)
# Gaussiana centrada em (-71.5, 10.0)
Z_maracaibo = gaussian(X, Y, -71.5, 9.8, 0.8, 0.8, 30) # Amplitude 30 BI barris

# Z total combinando as reservas
Z_reservas = Z_orinoco + Z_maracaibo

# Plotagem
fig = plt.figure(figsize=(14, 10))
ax = fig.add_subplot(111, projection='3d')

# Plotar superfície
surf = ax.plot_surface(X, Y, Z_reservas, cmap='viridis', edgecolor='none', alpha=0.9)

# Melhorar visual
ax.set_title('Visualização Volumétrica 3D das Reservas de Petróleo da Venezuela\n(Eixo Z representa volume de reservas em Bi Barris estimados)', fontsize=14)
ax.set_xlabel('Longitude')
ax.set_ylabel('Latitude')
ax.set_zlabel('Volume Estimado (Bilhões de Barris)')

# Adicionar contornos no chão para localização
ax.contour(X, Y, Z_reservas, zdir='z', offset=0, cmap='viridis')

# Texto explicativo no gráfico
ax.text(-65, 8.5, 300, "Faixa do Orinoco", color='black', fontsize=12, fontweight='bold')
ax.text(-72, 10, 50, "Bacia de Maracaibo", color='black', fontsize=10, fontweight='bold')

# Barra de cores
fig.colorbar(surf, ax=ax, shrink=0.5, aspect=5, label='Intensidade da Reserva')

# Ajustar ângulo de visão
ax.view_init(elev=30, azim=-60)

plt.savefig('visualizacao_3d_reservas.png', dpi=300)
print("Visualização 3D 'visualizacao_3d_reservas.png' gerada com sucesso!")
