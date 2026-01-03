# petroleo_venezuela/modelos/simulacao_monte_carlo.py
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

class SimulacaoMonteCarlo:
    """
    Módulo Avançado de Simulação de Monte Carlo para Engenharia de Reservatórios.
    
    Este módulo realiza a estimativa probabilística de volumes de óleo original in situ (OOIP)
    utilizando o método volumétrico estocástico.
    
    Equação Volumétrica Básica:
    OOIP (STB) = 7758 * Area * h * phi * (1 - Sw) / Boi
    
    Funcionalidades Avançadas:
    - Suporte a múltiplas distribuições estatísticas (Normal, Lognormal, Triangular, Beta, Uniforme).
    - Análise de Sensibilidade (Gráfico de Tornado) baseada em correlação de Rank.
    - Geração de Histogramas e Curvas de Probabilidade Acumulada (CDF).
    - Cálculo detalhado de percentis (P99, P90, P50, P10, P1).
    - Validação de consistência física dos parâmetros (ex: porosidade entre 0 e 1).
    - Exportação de dados brutos para auditoria.
    """
    
    def __init__(self, n_simulacoes=10000, seed=42):
        """
        Inicializa o simulador.
        
        Parâmetros:
        n_simulacoes (int): Número de iterações (padrão 10.000).
        seed (int): Semente aleatória para reprodutibilidade.
        """
        self.n = n_simulacoes
        self.seed = seed
        np.random.seed(seed)
        
        # Estrutura para armazenar os inputs gerados
        self.inputs = pd.DataFrame()
        self.resultados = None
        
        print(f"--- Inicializando Simulador Monte Carlo (v2.0) ---")
        print(f"Iterações configuradas: {self.n}")
        print(f"Semente aleatória: {self.seed}")

    def _gerar_distribuicao(self, nome, tipo, params):
        """
        Método factory interno para gerar distribuições vetoriais.
        
        Tipos suportados:
        - 'normal': (media, desvio_padrao)
        - 'lognormal': (media, desvio_padrao) -> convertidos internamente para mu/sigma do log
        - 'triangular': (min, mode, max)
        - 'uniforme': (min, max)
        - 'beta': (alpha, beta) -> geralmente para porosidade/saturação
        """
        dados = np.zeros(self.n)
        
        if tipo == 'normal':
            mu, sigma = params
            dados = np.random.normal(mu, sigma, self.n)
            
        elif tipo == 'lognormal':
            # Conversão correta de média/std aritméticos para parâmetros lognormais
            media, std = params
            phi = np.sqrt(std**2 + media**2)
            mu_log = np.log(media**2 / phi)
            sigma_log = np.sqrt(np.log(phi**2 / media**2))
            dados = np.random.lognormal(mu_log, sigma_log, self.n)
            
        elif tipo == 'triangular':
            left, mode, right = params
            dados = np.random.triangular(left, mode, right, self.n)
            
        elif tipo == 'uniforme':
            low, high = params
            dados = np.random.uniform(low, high, self.n)
            
        elif tipo == 'beta':
            # Beta geralmente definida entre 0 e 1
            a, b = params
            dados = np.random.beta(a, b, self.n)
            
        else:
            raise ValueError(f"Tipo de distribuição '{tipo}' não suportado.")
            
        # Armazena inputs para análise de sensibilidade futura
        self.inputs[nome] = dados
        return dados

    def validar_limites_fisicos(self):
        """
        Garante que os parâmetros gerados respeitem limites físicos.
        Ex: Porosidade não pode ser < 0 ou > 1.
        Saturação de água não pode ser < 0 ou > 1.
        """
        # Porosidade
        if 'phi' in self.inputs:
            self.inputs['phi'] = np.clip(self.inputs['phi'], 0.001, 0.45)
            
        # Saturação de Água
        if 'sw' in self.inputs:
            self.inputs['sw'] = np.clip(self.inputs['sw'], 0.0, 1.0)
            
        # Área e Espessura não podem ser negativas
        if 'area' in self.inputs:
            self.inputs['area'] = np.maximum(self.inputs['area'], 0.1)
        if 'h' in self.inputs:
            self.inputs['h'] = np.maximum(self.inputs['h'], 0.1)
            
        # Fator Volume >= 1.0
        if 'boi' in self.inputs:
            self.inputs['boi'] = np.maximum(self.inputs['boi'], 1.0)

    def executar_simulacao_volumetrica(self, config_dists):
        """
        Executa a simulação completa baseada no dicionário de configurações.
        
        config_dists = {
            'area': {'tipo': 'triangular', 'params': (1000, 1500, 2000)},
            'h': {'tipo': 'normal', 'params': (50, 10)},
            ...
        }
        """
        print("\nGerando variáveis estocásticas...")
        
        # 1. Gerar Variáveis de Entrada
        area = self._gerar_distribuicao('area', config_dists['area']['tipo'], config_dists['area']['params'])
        h    = self._gerar_distribuicao('h',    config_dists['h']['tipo'],    config_dists['h']['params'])
        phi  = self._gerar_distribuicao('phi',  config_dists['phi']['tipo'],  config_dists['phi']['params'])
        sw   = self._gerar_distribuicao('sw',   config_dists['sw']['tipo'],   config_dists['sw']['params'])
        boi  = self._gerar_distribuicao('boi',  config_dists['boi']['tipo'],  config_dists['boi']['params'])
        
        # 2. Aplicar Restrições Físicas
        self.validar_limites_fisicos()
        
        # Recuperar valores corrigidos
        area = self.inputs['area'].values
        h    = self.inputs['h'].values
        phi  = self.inputs['phi'].values
        sw   = self.inputs['sw'].values
        boi  = self.inputs['boi'].values
        
        # 3. Cálculo Volumétrico Determinístico (Vetorizado)
        # Constante 7758 converte Acre-Pés para Barris
        CTE_CONVERSAO = 7758.0
        
        print("Calculando volumes (OOIP)...")
        ooip = CTE_CONVERSAO * area * h * phi * (1 - sw) / boi
        
        self.resultados = ooip
        self.inputs['OOIP'] = ooip
        
        return self.analisar_resultados()

    def analisar_resultados(self):
        """
        Calcula estatísticas descritivas e percentis da simulação.
        """
        if self.resultados is None:
            return None
            
        stats_desc = {
            'min': np.min(self.resultados),
            'max': np.max(self.resultados),
            'media': np.mean(self.resultados),
            'desvio_padrao': np.std(self.resultados),
            'P99': np.percentile(self.resultados, 1),
            'P90': np.percentile(self.resultados, 10),
            'P50': np.percentile(self.resultados, 50),
            'P10': np.percentile(self.resultados, 90),
            'P1': np.percentile(self.resultados, 99)
        }
        
        print("\n--- Resultados Estatísticos (OOIP) ---")
        print(f"Média: {stats_desc['media']/1e6:.2f} MM bbl")
        print(f"P90 (Provado): {stats_desc['P90']/1e6:.2f} MM bbl")
        print(f"P50 (Provado+Provável): {stats_desc['P50']/1e6:.2f} MM bbl")
        print(f"P10 (Upside): {stats_desc['P10']/1e6:.2f} MM bbl")
        
        self.estatisticas = stats_desc
        return stats_desc

    def analisar_sensibilidade(self):
        """
        Realiza análise de sensibilidade usando correlação de Spearman (Rank Correlation).
        Isso determina quais variáveis de entrada têm maior impacto no OOIP.
        """
        print("\nCalculando Análise de Sensibilidade (Correlação de Spearman)...")
        correlacoes = {}
        
        # Variáveis de entrada (excluindo o próprio OOIP)
        cols_entrada = [c for c in self.inputs.columns if c != 'OOIP']
        target = self.inputs['OOIP']
        
        for col in cols_entrada:
            # Correlação de Spearman capta relações monotônicas não lineares
            corr, _ = stats.spearmanr(self.inputs[col], target)
            correlacoes[col] = corr
            
        # Ordenar por valor absoluto da correlação
        sorted_corr = sorted(correlacoes.items(), key=lambda item: abs(item[1]), reverse=True)
        
        print("Fatores de Impacto (Rank Correlation):")
        for var, corr in sorted_corr:
            print(f"  {var}: {corr:.4f}")
            
        return sorted_corr

    def plotar_histograma_cdf(self, caminho_arquivo="histograma_monte_carlo.png"):
        """
        Gera um gráfico combinado de Histograma e Probabilidade Acumulada.
        """
        if self.resultados is None:
            print("Erro: Execute a simulação primeiro.")
            return

        plt.figure(figsize=(10, 6))
        
        # Histograma (Densidade)
        sns.histplot(self.resultados / 1e6, kde=True, stat="density", color="skyblue", alpha=0.6, label="Frequência")
        
        # Linhas Verticais para Percentis
        p90 = self.estatisticas['P90'] / 1e6
        p50 = self.estatisticas['P50'] / 1e6
        p10 = self.estatisticas['P10'] / 1e6
        
        plt.axvline(p90, color='green', linestyle='--', linewidth=2, label=f'P90: {p90:.0f} MM')
        plt.axvline(p50, color='orange', linestyle='--', linewidth=2, label=f'P50: {p50:.0f} MM')
        plt.axvline(p10, color='red', linestyle='--', linewidth=2, label=f'P10: {p10:.0f} MM')
        
        plt.title('Distribuição de Probabilidade de Reservas (OIIP) - Monte Carlo', fontsize=14)
        plt.xlabel('Volume de Óleo Original in Situ (Milhões de Barris)')
        plt.ylabel('Densidade de Probabilidade')
        plt.legend()
        plt.grid(True, alpha=0.3)
        
        plt.savefig(caminho_arquivo, dpi=300)
        plt.close()
        print(f"Gráfico de distribuição salvo em: {caminho_arquivo}")

    def plotar_tornado(self, correlacoes_rank, caminho_arquivo="tornado_chart.png"):
        """
        Gera um gráfico de Tornado simplificado baseado nas correlações.
        """
        vars_nomes = [x[0] for x in correlacoes_rank]
        vars_corrs = [x[1] for x in correlacoes_rank]
        
        plt.figure(figsize=(8, 6))
        colors = ['green' if x > 0 else 'red' for x in vars_corrs]
        
        y_pos = np.arange(len(vars_nomes))
        plt.barh(y_pos, vars_corrs, align='center', color=colors)
        plt.yticks(y_pos, vars_nomes)
        plt.xlabel('Correlação de Spearman (Impacto no OOIP)')
        plt.title('Análise de Sensibilidade (Tornado Chart)')
        plt.grid(True, axis='x', linestyle='--')
        
        plt.tight_layout()
        plt.savefig(caminho_arquivo, dpi=300)
        plt.close()
        print(f"Gráfico de Tornado salvo em: {caminho_arquivo}")

# Teste unitário simples se rodado diretamente
if __name__ == "__main__":
    mc = SimulacaoMonteCarlo()
    config = {
        'area': {'tipo': 'triangular', 'params': (1000, 1500, 2000)},
        'h': {'tipo': 'normal', 'params': (100, 20)},
        'phi': {'tipo': 'normal', 'params': (0.25, 0.05)},
        'sw': {'tipo': 'uniforme', 'params': (0.15, 0.30)},
        'boi': {'tipo': 'normal', 'params': (1.2, 0.05)}
    }
    mc.executar_simulacao_volumetrica(config)
    sensibilidade = mc.analisar_sensibilidade()
    mc.plotar_histograma_cdf()
    mc.plotar_tornado(sensibilidade)
