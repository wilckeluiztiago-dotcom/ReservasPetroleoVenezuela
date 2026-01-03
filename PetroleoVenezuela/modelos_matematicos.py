import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

# Dados Históricos de Produção da Venezuela (Milhares de Barris por Dia - bpd)
# Fontes aproximadas baseadas na pesquisa (BP, OPEC, etc.)
# Anos: 1970 a 2024
anos = np.array([
    1970, 1975, 1980, 1985, 1990, 1995, 1997, 1998, 2000, 2002, 2005, 2006, 2008, 
    2010, 2012, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024
])

producao_real = np.array([
    3700, 2500, 2200, 1700, 2100, 2800, 3300, 3100, 3200, 2600, 3100, 3200, 2400,
    3100, 2800, 2600, 2500, 2355, 1863, 1500, 1000, 527, 650, 703, 750, 893
]) * 1000 * 365 # Convertendo para barris/ano aproximados

# Reservas Provadas (Barris) - Fonte: OPEC/BP
reservas_provadas_totais = 303e9 

print(f"--- Relatório de Modelagem de Petróleo da Venezuela ---")
print(f"Autor: Luiz Tiago Wilcke")
print(f"Reservas Provadas Totais: {reservas_provadas_totais / 1e9} Bilhões de Barris")

# 1. Ajuste da Curva de Hubbert (Modelo Logístico Derivado)
# A derivada da função logística (Curva de Hubbert) descreve a produção anual baseada num recurso finito.
# P(t) = (2 * Q_max * exp(-k*(t-t_pico))) / (1 + exp(-k*(t-t_pico)))^2
# Onde:
# Q_max = Recurso total recuperável final (URR)
# k = Taxa de crescimento logístico
# t_pico = Ano do pico de produção

def modelo_hubbert(t, q_max, k, t_pico):
    return (2 * q_max * np.exp(-k * (t - t_pico))) / (1 + np.exp(-k * (t - t_pico)))**2

# Estimativa inicial para os parâmetros [Q_max, k, t_pico]
# Q_max: Assumindo algo maior que as reservas provadas atuais + o que já foi produzido (aprox 500 Bi totais para o teste)
# O Hubbert clássico muitas vezes subestima reservas não convencionais (como Orinoco), então ajustaremos os dados.
p0 = [500e9, 0.05, 2000]

try:
    # Ajustando o modelo aos dados históricos
    parametros_otimos, covariancia = curve_fit(modelo_hubbert, anos, producao_real, p0=p0, maxfev=10000)
    q_max_est, k_est, t_pico_est = parametros_otimos

    print(f"\n--- Resultados do Modelo de Hubbert ---")
    print(f"Rec recurso Total Estimado (URR): {q_max_est / 1e9:.2f} Bilhões de Barris")
    print(f"Taxa de Declínio/Crescimento (k): {k_est:.4f}")
    print(f"Ano do Pico Estimado (Teórico): {t_pico_est:.1f}")

    # Gerar dados futuros para o gráfico
    anos_futuros = np.arange(1950, 2100)
    producao_projetada = modelo_hubbert(anos_futuros, *parametros_otimos)

    plt.figure(figsize=(10, 6))
    plt.plot(anos, producao_real / 1e9, 'ro', label='Produção Histórica Real (Bi Barris/Ano)')
    plt.plot(anos_futuros, producao_projetada / 1e9, 'b-', label='Curva de Hubbert Ajustada')
    
    plt.title('Modelo de Produção de Petróleo da Venezuela (Hubbert)')
    plt.xlabel('Ano')
    plt.ylabel('Produção Anual (Bilhões de Barris)')
    plt.grid(True)
    plt.legend()
    plt.savefig('grafico_hubbert_venezuela.png')
    print("Gráfico 'grafico_hubbert_venezuela.png' gerado com sucesso.")

except Exception as e:
    print(f"Erro ao ajustar Curva de Hubbert: {e}")

# 2. Modelo de Declínio Exponencial (Simples) para Curto Prazo
# Considerando o pico recente (ex: 2006) e a queda.
# P(t) = P_i * exp(-d_i * t)

print(f"\n--- Análise de Declínio Recente ---")
# Pegando dados de 2010 a 2020 (período de queda acentuada)
anos_queda = anos[13:22]
prod_queda = producao_real[13:22]

# Log-transformação para ajuste linear: ln(P) = ln(Pi) - d*t
log_prod = np.log(prod_queda)
coeficientes = np.polyfit(anos_queda, log_prod, 1) # A inclinação é -d
taxa_declinio = -coeficientes[0]

print(f"Taxa de Declínio Anual Recente (2010-2020): {taxa_declinio*100:.2f}%")

# Projeção Linear de Recuperação (Cenário Otimista baseado em 2021-2024)
anos_recuperacao = anos[21:]
prod_recuperacao = producao_real[21:]
if len(anos_recuperacao) > 1:
    coef_recup = np.polyfit(anos_recuperacao, prod_recuperacao, 1)
    tendencia_recup = coef_recup[0]
    print(f"Tendência de Recuperação Atual (2021-2024): +{tendencia_recup/1e6:.2f} Milhões de Barris/Ano (aprox)")

