# petroleo_venezuela/analise/economica.py
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

class AnaliseEconomica:
    """
    Módulo Avançado de Análise Econômica de Projetos de Petróleo (E&P).
    
    Implementa um modelo detalhado de Fluxo de Caixa Descontado (DCF),
    considerando regimes fiscais, depreciação, inflação e métricas de investimento.
    
    Principais Funcionalidades:
    - Cálculo de Receita Bruta baseada em curvas de produção e preço.
    - Modelagem de custos (CAPEX, OPEX Fixo, OPEX Variável).
    - Regime Fiscal: Royalties, Imposto de Renda.
    - Depreciação de ativos.
    - Indicadores: VPL (NPV), TIR (IRR), Payback, ROI, Ponto de Equilíbrio (Break-even).
    """

    def __init__(self, tma=0.10):
        """
        tma: Taxa Mínima de Atratividade (Taxa de Desconto Anual).
        """
        self.tma = tma
        self.fluxo_caixa_df = None
        
    def executar_avaliacao_economica(self, 
                                     anos, 
                                     producao_anual_bb, 
                                     preco_oleo_series,
                                     capex_inicial,
                                     opex_fixo_anual,
                                     opex_variavel_por_bbl,
                                     taxa_royalty=0.1667, # 1/6 (Padrão) ou 30% Venezuela Esp.
                                     aliquota_ir=0.34,    # Imposto de Renda
                                     inflacao_anual=0.02):
        """
        Computa o fluxo de caixa completo do projeto.
        
        Parâmetros:
        anos (list): Lista de anos do projeto.
        producao_anual_bb (list): Produção em barris por ano.
        preco_oleo_series (list/float): Preço do barril (constante ou série anual).
        capex_inicial (float): Investimento inicial (Ano 0).
        ...
        """
        n_anos = len(anos)
        
        # Ajustar input de preço para série se for constante
        if isinstance(preco_oleo_series, (int, float)):
            preco_oleo_series = [preco_oleo_series] * n_anos
            
        dados = {
            'Ano': anos,
            'Producao_Bbl': producao_anual_bb,
            'Preco_Unit_Nominal': np.array(preco_oleo_series)
        }
        df = pd.DataFrame(dados)
        
        # 1. Ajuste inflacionário nos custos
        fator_inflacao = np.array([(1 + inflacao_anual)**(i) for i in range(n_anos)])
        
        # 2. Receita Bruta
        df['Receita_Bruta'] = df['Producao_Bbl'] * df['Preco_Unit_Nominal']
        
        # 3. Royalties (Incinem sobre Receita Bruta)
        df['Royalties'] = df['Receita_Bruta'] * taxa_royalty
        df['Receita_Liquida'] = df['Receita_Bruta'] - df['Royalties']
        
        # 4. Custos Operacionais (OPEX)
        df['OPEX_Fixo'] = opex_fixo_anual * fator_inflacao
        df['OPEX_Variavel'] = df['Producao_Bbl'] * opex_variavel_por_bbl * fator_inflacao
        df['OPEX_Total'] = df['OPEX_Fixo'] + df['OPEX_Variavel']
        
        # 5. Depreciação (Linear Simplificada do CAPEX ao longo de 10 anos ou vida útil)
        vida_depreciacao = min(10, n_anos)
        depreciacao_anual = capex_inicial / vida_depreciacao
        df['Depreciacao'] = 0.0
        df.loc[:vida_depreciacao-1, 'Depreciacao'] = depreciacao_anual
        
        # 6. Lucro Tributável
        df['EBITDA'] = df['Receita_Liquida'] - df['OPEX_Total']
        df['Lucro_Tributavel'] = df['EBITDA'] - df['Depreciacao']
        
        # 7. Imposto de Renda (Assumindo sem prejuízo acumulado para simplificação, ou prejuízo zera imposto)
        df['IR'] = df['Lucro_Tributavel'].apply(lambda x: x * aliquota_ir if x > 0 else 0)
        
        # 8. Fluxo de Caixa Livre (Free Cash Flow)
        # FCF = EBITDA - IR - CAPEX (Considerando Capex no Ano 0 ou distribuído)
        
        # Tratamento especial para o Ano 0 (Investimento)
        # Normalmente o array de anos começa em 1, vamos inserir o Ano 0 no topo se necessário
        # Mas aqui assumiremos CAPEX concentrado no "Ano 0" virtual ou distribuído
        
        df['CAPEX'] = 0.0
        # Simplificação: CAPEX todo no ano 1 (ou pré-ano 1, vamos subtrair do VPL global)
        # Para modelagem tabular, vamos considerar fluxo do ano 1 em diante e descontar Capex inicial do VPL final
        
        df['Fluxo_Caixa_Operacional'] = df['EBITDA'] - df['IR']
        df['Fluxo_Caixa_Liquido'] = df['Fluxo_Caixa_Operacional'] - df['CAPEX'] # Capex de manutenção/abandono entra aqui se houver
        
        # Cálculo de Fatores de Desconto
        df['Fator_Desconto'] = [1 / ((1 + self.tma)**t) for t in range(1, n_anos + 1)] # Assumindo t=1, 2...
        df['Fluxo_Descontado'] = df['Fluxo_Caixa_Liquido'] * df['Fator_Desconto']
        
        self.fluxo_caixa_df = df
        self.capex_inicial = capex_inicial
        
        return df

    def calcular_indicadores(self):
        """Calcula VPL, TIR, ROI e outros KPIs."""
        if self.fluxo_caixa_df is None:
            return {}
            
        fluxos = self.fluxo_caixa_df['Fluxo_Caixa_Liquido'].values
        fluxo_completo = np.insert(fluxos, 0, -self.capex_inicial) # Insere Capex no t=0
        
        # VPL
        vpl = np.npv(self.tma, fluxo_completo)
        
        # TIR (IRR)
        try:
            tir = np.irr(fluxo_completo)
        except:
            tir = np.nan
            
        # ROI (Retorno sobre Investimento)
        # (Lucro Total / Investimento)
        lucro_total = np.sum(fluxos)
        roi = lucro_total / self.capex_inicial
        
        # Payback Descontado
        fluxo_desc = self.fluxo_caixa_df['Fluxo_Descontado'].values
        fluxo_desc_acum = np.cumsum(np.insert(fluxo_desc, 0, -self.capex_inicial))
        
        # Achar ano onde fica positivo
        payback = np.nan
        for i, val in enumerate(fluxo_desc_acum):
            if val >= 0:
                payback = i # Ano aproximado
                break
                
        indicadores = {
            'VPL': vpl,
            'TIR': tir,
            'ROI': roi,
            'Payback_Anos': payback,
            'Capex_Total': self.capex_inicial,
            'Receita_Bruta_Total': self.fluxo_caixa_df['Receita_Bruta'].sum(),
            'Impostos_Totais': self.fluxo_caixa_df['IR'].sum() + self.fluxo_caixa_df['Royalties'].sum()
        }
        
        print("\n--- Indicadores Econômicos ---")
        print(f"VPL (@{self.tma*100}%): $ {vpl/1e6:,.2f} Milhões")
        print(f"TIR: {tir*100:.2f}%")
        print(f"ROI: {roi:.2f}x")
        print(f"Payback: {payback} anos")
        
        return indicadores

    def plotar_fluxo_caixa(self, caminho_arquivo="fluxo_caixa_economico.png"):
        if self.fluxo_caixa_df is None: return
        
        df = self.fluxo_caixa_df
        anos = df['Ano']
        fcl = df['Fluxo_Caixa_Liquido'] / 1e6
        acumulado = np.cumsum(np.insert(fcl.values, 0, -self.capex_inicial/1e6))
        anos_plot = np.insert(anos.values, 0, anos.values[0]-1)
        
        fig, ax1 = plt.subplots(figsize=(12, 6))
        
        # Barras anuais
        colors = ['red' if x < 0 else 'green' for x in fcl]
        ax1.bar(anos, fcl, color=colors, alpha=0.6, label='Fluxo de Caixa Anual')
        ax1.set_xlabel('Ano')
        ax1.set_ylabel('Fluxo de Caixa (Milhões USD)', color='black')
        
        # Linha acumulada
        ax2 = ax1.twinx()
        ax2.plot(anos_plot, acumulado, color='blue', linewidth=2, marker='o', label='Acumulado')
        ax2.set_ylabel('Fluxo Acumulado (Milhões USD)', color='blue')
        
        # Linha zero
        ax1.axhline(0, color='black', linewidth=1, linestyle='--')
        
        plt.title(f'Fluxo de Caixa do Projeto (VPL: ${np.npv(self.tma, np.insert(fcl.values*1e6, 0, -self.capex_inicial))/1e6:.1f} MM)')
        
        # Legenda combinada
        lines1, labels1 = ax1.get_legend_handles_labels()
        lines2, labels2 = ax2.get_legend_handles_labels()
        ax1.legend(lines1 + lines2, labels1 + labels2, loc='upper left')
        
        plt.grid(True, alpha=0.3)
        plt.savefig(caminho_arquivo, dpi=300)
        plt.close()
        print(f"Gráfico financeiro salvo em: {caminho_arquivo}")

# Teste unitário
if __name__ == "__main__":
    eco = AnaliseEconomica(tma=0.10)
    anos = list(range(2025, 2045))
    # Produção decadente simulada
    prod = [10e6 * (0.90**t) for t in range(20)] 
    eco.executar_avaliacao_economica(
        anos=anos,
        producao_anual_bb=prod,
        preco_oleo_series=70.0,
        capex_inicial=500e6,
        opex_fixo_anual=20e6,
        opex_variavel_por_bbl=12.0
    )
    eco.calcular_indicadores()
    eco.plotar_fluxo_caixa()
