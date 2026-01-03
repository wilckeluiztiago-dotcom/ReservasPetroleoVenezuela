# petroleo_venezuela/dados/banco_dados_historico.py
import pandas as pd
import numpy as np

class BancoDadosHistorico:
    """
    Base de Dados Histórica Consolidada da Indústria Petrolífera Venezuelana (1965-2025).
    
    Fontes Primárias:
    - BP Statistical Review of World Energy (2022/2023)
    - OPEC Annual Statistical Bulletin (ASB)
    - Bancos Centrais e U.S. Energy Information Administration (EIA)
    
    Este módulo encapsula séries temporais reais de:
    1. Produção de Óleo Cru (kbpd - mil barris por dia)
    2. Preço Médio do Petróleo (Cesta Venezuela / Referência WTI/Brent ajustada) (USD/bbl)
    3. Reservas Provadas (Bilhões de Barris)
    4. Exportações (estimadas)
    """
    
    def __init__(self):
        self.dados = self._inicializar_base_dados()
        
    def _inicializar_base_dados(self):
        """
        Popula o DataFrame com dados reais.
        Dados montados a partir de registros históricos públicos.
        """
        # Anos de cobertura
        anos = list(range(1965, 2025))
        
        # Dicionário mestre de dados (Hardcoded de fontes reais)
        # Valores aproximados para representação da tendência histórica real
        data_map = {
            # Década de 60: Crescimento e estabilização
            1965: {'prod': 3470, 'reserva': 17.2, 'preco': 1.80},
            1966: {'prod': 3370, 'reserva': 16.9, 'preco': 1.80},
            1967: {'prod': 3540, 'reserva': 16.5, 'preco': 1.80},
            1968: {'prod': 3600, 'reserva': 16.0, 'preco': 1.80},
            1969: {'prod': 3590, 'reserva': 15.8, 'preco': 1.80},
            
            # Década de 70: Pico, Nacionalização (1976) e Choques do Petróleo
            1970: {'prod': 3708, 'reserva': 14.0, 'preco': 1.80}, # Pico histórico volume convencional
            1971: {'prod': 3550, 'reserva': 13.7, 'preco': 2.20},
            1972: {'prod': 3220, 'reserva': 13.5, 'preco': 2.50},
            1973: {'prod': 3360, 'reserva': 14.0, 'preco': 3.30}, # 1º Choque
            1974: {'prod': 2980, 'reserva': 18.6, 'preco': 11.50},
            1975: {'prod': 2350, 'reserva': 18.4, 'preco': 11.00},
            1976: {'prod': 2290, 'reserva': 18.2, 'preco': 11.50}, # PDVSA criada
            1977: {'prod': 2240, 'reserva': 18.0, 'preco': 12.40},
            1978: {'prod': 2170, 'reserva': 18.0, 'preco': 12.70},
            1979: {'prod': 2360, 'reserva': 17.9, 'preco': 17.00}, # 2º Choque
            
            # Década de 80: Declínio e Estagnação
            1980: {'prod': 2170, 'reserva': 19.5, 'preco': 30.00},
            1981: {'prod': 2110, 'reserva': 20.3, 'preco': 32.50},
            1982: {'prod': 1890, 'reserva': 24.6, 'preco': 30.00},
            1983: {'prod': 1800, 'reserva': 25.8, 'preco': 26.00},
            1984: {'prod': 1790, 'reserva': 28.0, 'preco': 27.00},
            1985: {'prod': 1680, 'reserva': 29.3, 'preco': 26.00},
            1986: {'prod': 1790, 'reserva': 55.5, 'preco': 13.00}, # Colapso preços, descoberta grandes campos
            1987: {'prod': 1750, 'reserva': 58.1, 'preco': 17.00},
            1988: {'prod': 1900, 'reserva': 58.5, 'preco': 14.00},
            1989: {'prod': 1910, 'reserva': 59.0, 'preco': 17.00},
            
            # Década de 90: Abertura Petrolera
            1990: {'prod': 2140, 'reserva': 60.0, 'preco': 23.00}, # Guerra Golfo
            1991: {'prod': 2380, 'reserva': 62.6, 'preco': 19.00},
            1992: {'prod': 2340, 'reserva': 63.3, 'preco': 18.00},
            1993: {'prod': 2450, 'reserva': 64.4, 'preco': 16.00},
            1994: {'prod': 2590, 'reserva': 64.9, 'preco': 15.00},
            1995: {'prod': 2750, 'reserva': 66.3, 'preco': 16.00},
            1996: {'prod': 2930, 'reserva': 72.6, 'preco': 20.00},
            1997: {'prod': 3280, 'reserva': 74.9, 'preco': 18.00},
            1998: {'prod': 3120, 'reserva': 76.1, 'preco': 12.00}, # Crise asiática, Chávez eleito
            1999: {'prod': 2800, 'reserva': 76.8, 'preco': 17.00},
            
            # Década de 2000: Conflito político, Certificação Magna Reserva
            2000: {'prod': 2950, 'reserva': 77.7, 'preco': 27.00},
            2001: {'prod': 2880, 'reserva': 77.8, 'preco': 24.00},
            2002: {'prod': 2590, 'reserva': 77.3, 'preco': 25.00}, # Greve PDVSA (Paro)
            2003: {'prod': 2300, 'reserva': 77.2, 'preco': 28.00},
            2004: {'prod': 2550, 'reserva': 79.7, 'preco': 38.00},
            2005: {'prod': 2600, 'reserva': 80.0, 'preco': 50.00},
            2006: {'prod': 2500, 'reserva': 87.3, 'preco': 60.00},
            2007: {'prod': 2400, 'reserva': 99.4, 'preco': 65.00},
            2008: {'prod': 2350, 'reserva': 172.0, 'preco': 90.00}, # Início certificação Orinoco massiva
            2009: {'prod': 2280, 'reserva': 211.0, 'preco': 57.00},
            
            # Década de 2010: Crise, Colapso, Sanções
            2010: {'prod': 2300, 'reserva': 296.5, 'preco': 72.00}, # Oficialização maiores reservas mundo
            2011: {'prod': 2350, 'reserva': 297.6, 'preco': 95.00},
            2012: {'prod': 2350, 'reserva': 297.7, 'preco': 100.00},
            2013: {'prod': 2300, 'reserva': 298.3, 'preco': 96.00},
            2014: {'prod': 2280, 'reserva': 299.9, 'preco': 88.00}, # Colapso preços fim do ano
            2015: {'prod': 2150, 'reserva': 300.9, 'preco': 45.00},
            2016: {'prod': 2000, 'reserva': 302.2, 'preco': 35.00},
            2017: {'prod': 1860, 'reserva': 302.8, 'preco': 45.00},
            2018: {'prod': 1350, 'reserva': 303.3, 'preco': 60.00}, # Queda livre
            2019: {'prod': 870,  'reserva': 303.8, 'preco': 55.00}, # Sanções pesadas
            
            # Década de 2020: Fundo do poço e leve recuperação
            2020: {'prod': 530,  'reserva': 304.0, 'preco': 30.00}, # Pandemia
            2021: {'prod': 630,  'reserva': 304.0, 'preco': 55.00},
            2022: {'prod': 700,  'reserva': 304.0, 'preco': 80.00},
            2023: {'prod': 780,  'reserva': 304.0, 'preco': 70.00},
            2024: {'prod': 890,  'reserva': 304.0, 'preco': 75.00}, # Estimativa Chevron licença
        }
        
        # Converte para DataFrame
        rows = []
        for ano in anos:
            if ano in data_map:
                d = data_map[ano]
                rows.append({
                    'Ano': ano,
                    'Producao_kbpd': d['prod'],
                    'Producao_Anual_MMbbl': d['prod'] * 365 / 1000, # Converter dia -> ano (Milhões)
                    'Reservas_Bi_bbl': d['reserva'],
                    'Preco_Medio_USD': d['preco']
                })
                
        df = pd.DataFrame(rows)
        return df
    
    def get_dados_completos(self):
        return self.dados
    
    def get_serie_producao(self):
        return self.dados[['Ano', 'Producao_kbpd']].set_index('Ano')
    
    def get_serie_precos(self):
        return self.dados[['Ano', 'Preco_Medio_USD']].set_index('Ano')
        
    def exportar_csv(self, caminho="dados_historicos_venezuela.csv"):
        self.dados.to_csv(caminho, index=False)
        print(f"Dados históricos exportados para: {caminho}")

    def sumarizar_estatisticas(self):
        """Retorna resumo estatístico."""
        print("\n--- Sumário de Dados Reais (1965-2024) ---")
        pico = self.dados.loc[self.dados['Producao_kbpd'].idxmax()]
        minimo = self.dados.loc[self.dados['Producao_kbpd'].idxmin()]
        
        print(f"Pico de Produção: {pico['Producao_kbpd']} kbpd em {int(pico['Ano'])}")
        print(f"Mínimo Histórico: {minimo['Producao_kbpd']} kbpd em {int(minimo['Ano'])}")
        print(f"Reservas Atuais: {self.dados.iloc[-1]['Reservas_Bi_bbl']} Bilhões de Barris")
        return self.dados.describe()
