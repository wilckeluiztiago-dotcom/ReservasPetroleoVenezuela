# main.py
import sys
import os
import numpy as np

# Adiciona o diretório atual ao path
sys.path.append(os.getcwd())

from petroleo_venezuela.config import *
from petroleo_venezuela.dados.banco_dados_historico import BancoDadosHistorico
from petroleo_venezuela.modelos.simulacao_monte_carlo import SimulacaoMonteCarlo
from petroleo_venezuela.modelos.declinio_arps import DeclinioArps
from petroleo_venezuela.analise.economica import AnaliseEconomica
from petroleo_venezuela.mapas.mapa_reservas_2d import MapaReservas2D
from petroleo_venezuela.mapas.mapa_infraestrutura import MapaInfraestrutura
from petroleo_venezuela.mapas.visualizacao_3d import Visualizacao3D
from petroleo_venezuela.mapas.mapa_calor import MapaCalorReservas
from petroleo_venezuela.mapas.corte_geologico import CorteGeologico
from petroleo_venezuela.relatorios.gerador_relatorio import GeradorRelatorio

def main():
    print(f"\n{'='*60}")
    print(f" INICIANDO SISTEMA INTEGRADO DE PETRÓLEO VENEZUELA {VERSAO}")
    print(f" Autor: {AUTOR}")
    print(f"{'='*60}\n")
    
    # Criar diretórios
    os.makedirs(DIR_SAIDA_MAPAS, exist_ok=True)
    os.makedirs(DIR_SAIDA_RELATORIOS, exist_ok=True)
    
    # Inicializar Relatório
    relatorio = GeradorRelatorio()
    relatorio.adicionar_paragrafo("Este documento apresenta os resultados da simulação integrada dos recursos petrolíferos.")

    # ---------------------------------------------------------
    # 1. Simulação Estocástica de Reservas (Monte Carlo Avançado)
    # ---------------------------------------------------------
    print(">>> [1/6] Executando Análise Probabilística de Reservas (Monte Carlo)...")
    relatorio.adicionar_secao("1. Estimativa Probabilística de Reservas (OOIP)")
    
    mc = SimulacaoMonteCarlo(n_simulacoes=5000)
    
    # Configuração de incertezas para um bloco típico da Faixa do Orinoco
    config_orinoco = {
        'area': {'tipo': 'triangular', 'params': (20000, 25000, 30000)}, # Acres
        'h':    {'tipo': 'normal',    'params': (150, 30)},              # Espessura útil (ft)
        'phi':  {'tipo': 'beta',      'params': (5, 2)},                 # Porosidade (Beta skewed high)
        'sw':   {'tipo': 'uniforme',  'params': (0.10, 0.25)},           # Saturação de água
        'boi':  {'tipo': 'normal',    'params': (1.05, 0.02)}            # Óleo pesado, pouco gás
    }
    
    mc.executar_simulacao_volumetrica(config_orinoco)
    stats_mc = mc.estatisticas
    sensibilidade = mc.analisar_sensibilidade()
    
    # Gráficos MC
    mc.plotar_histograma_cdf(f"{DIR_SAIDA_MAPAS}monte_carlo_histograma.png")
    mc.plotar_tornado(sensibilidade, f"{DIR_SAIDA_MAPAS}monte_carlo_tornado.png")
    
    # Adicionar ao relatório
    relatorio.adicionar_subsecao("Estatísticas Volumétricas")
    relatorio.adicionar_tabela_chave_valor({
        "Média (MM bbl)": stats_mc['media']/1e6,
        "P90 (Provado - MM bbl)": stats_mc['P90']/1e6,
        "P50 (Provável - MM bbl)": stats_mc['P50']/1e6,
        "P10 (Possível - MM bbl)": stats_mc['P10']/1e6
    })

    # ---------------------------------------------------------
    # 2. Análise de Produção e Declínio (DADOS REAIS)
    # ---------------------------------------------------------
    print("\n>>> [2/6] Analisando Declínio de Produção com Dados Reais...")
    relatorio.adicionar_secao("2. Análise Histórica de Produção (Dados Reais)")
    
    # Carregar Banco de Dados Real
    bd = BancoDadosHistorico()
    df_real = bd.get_dados_completos()
    
    # Analisar período de colapso recente (2014-2020)
    df_colapso = df_real[(df_real['Ano'] >= 2014) & (df_real['Ano'] <= 2020)]
    anos_colapso = df_colapso['Ano'].values
    prod_colapso = df_colapso['Producao_kbpd'].values * 1000 # Converter para bpd
    
    # Ajuste Arps nos dados reais
    # Para ajuste, normalizar tempo t=0 em 2014
    tempos = anos_colapso - anos_colapso[0]
    try:
        arps_params = DeclinioArps.ajustar_curva(tempos, prod_colapso)
        if arps_params is not None:
            qi_real, di_real, b_real = arps_params
            msg_arps = f"Ajuste Arps (2014-2020): Declínio Anual Inicial (Di) = {di_real*100:.2f}%, b = {b_real:.2f}"
        else:
            msg_arps = "Não foi possível convergir o ajuste Arps para os dados complexos reais."
    except Exception as e:
        msg_arps = f"Erro no ajuste: {e}"
        
    relatorio.adicionar_paragrafo("Foi utilizada a base de dados oficial da OPEP/BP (1965-2024).")
    relatorio.adicionar_paragrafo(f"Pico histórico: {df_real['Producao_kbpd'].max()} kbpd.")
    relatorio.adicionar_paragrafo(msg_arps)
    
    stat_dados = bd.sumarizar_estatisticas()

    # ---------------------------------------------------------
    # 3. Análise Econômica (VPL/TIR)
    # ---------------------------------------------------------
    print("\n>>> [3/6] Realizando Avaliação Econômica (DCF)...")
    relatorio.adicionar_secao("3. Viabilidade Econômica (Projeto Tipo)")
    
    eco = AnaliseEconomica(tma=0.12) # 12% Desconto para risco país
    
    # Perfil de produção de 20 anos baseado no P50 do Monte Carlo (escalado para um cluster de poços)
    # Vamos assumir que vamos drenar 10% do P50 ao longo de 20 anos
    reservas_alvo = stats_mc['P50'] * 0.10
    anos_projeto = list(range(2026, 2046))
    
    # Curva de produção simplificada (Ramp-up + Plateau + Decline)
    # Totalizando 'reservas_alvo'
    perfil_prod = np.zeros(20)
    perfil_prod[0:2] = [0.05, 0.15] # Ramp up
    perfil_prod[2:8] = 0.20 # Plateau arbitrário alto para teste, normalizar depois
    perfil_prod[8:] = [0.20 * (0.85**t) for t in range(12)] # Decline
    
    perfil_prod = perfil_prod / np.sum(perfil_prod) * reservas_alvo # Normalizar para volume total
    
    eco.executar_avaliacao_economica(
        anos=anos_projeto,
        producao_anual_bb=perfil_prod,
        preco_oleo_series=65.0, # Preço base conservador
        capex_inicial=1500e6,   # $1.5 Bi Investimento
        opex_fixo_anual=50e6,
        opex_variavel_por_bbl=18.0,
        taxa_royalty=0.30       # Regime Venezuela Heavy Oil
    )
    
    kpis = eco.calcular_indicadores()
    eco.plotar_fluxo_caixa(f"{DIR_SAIDA_MAPAS}economico_fluxo_caixa.png")
    
    relatorio.adicionar_subsecao("Indicadores Financeiros")
    relatorio.adicionar_tabela_chave_valor({
        "VPL @ 12% (USD)": f"$ {kpis['VPL']/1e6:,.2f} MM",
        "TIR (%)": f"{kpis['TIR']*100:.2f} %",
        "ROI (x)": f"{kpis['ROI']:.2f}x",
        "Payback (Anos)": f"{kpis.get('Payback_Anos', 'N/A')}",
        "Impostos Govt. (USD)": f"$ {kpis['Impostos_Totais']/1e6:,.2f} MM"
    })

    # ---------------------------------------------------------
    # 4. Geração de Mapas Avançados
    # ---------------------------------------------------------
    print("\n>>> [4/6] Renderizando Mapas Cartográficos...")
    relatorio.adicionar_secao("4. Cartografia e Visualização")
    
    # Mapa Infraestrutura
    mapa_infra = MapaInfraestrutura()
    mapa_infra.gerar_mapa_infra(f"{DIR_SAIDA_MAPAS}mapa_infraestrutura_rede.png")
    
    # Mapa Calor
    mapa_calor = MapaCalorReservas()
    mapa_calor.gerar_heatmap(f"{DIR_SAIDA_MAPAS}mapa_calor_densidade.png")
    
    relatorio.adicionar_lista([
        "Mapa de Infraestrutura gerado com sucesso.",
        "Mapa de Calor (Heatmap) de densidade de reservas gerado."
    ])

    # ---------------------------------------------------------
    # 5. Visualização 3D e Geológica
    # ---------------------------------------------------------
    print("\n>>> [5/6] Renderizando Modelos 3D e Estratigrafia...")
    
    viz3d = Visualizacao3D()
    viz3d.gerar_cubo_reservas(f"{DIR_SAIDA_MAPAS}modelo_3d_volumetrico.png")
    
    corte = CorteGeologico()
    corte.gerar_perfil_estratigrafico(f"{DIR_SAIDA_MAPAS}corte_geologico_orinoco.png", bacia="Orinoco")
    corte.gerar_perfil_estratigrafico(f"{DIR_SAIDA_MAPAS}corte_geologico_maracaibo.png", bacia="Maracaibo")

    relatorio.adicionar_paragrafo("Foram gerados modelos tridimensionais das acumulações e cortes estratigráficos esquemáticos das principais bacias.")

    # ---------------------------------------------------------
    # 6. Finalização
    # ---------------------------------------------------------
    print("\n>>> [6/6] Finalizando...")
    relatorio.salvar()
    print(f"Processo concluído. Relatório disponível em: {relatorio.caminho}")

if __name__ == "__main__":
    main()
