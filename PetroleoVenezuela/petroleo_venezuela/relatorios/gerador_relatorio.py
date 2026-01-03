# petroleo_venezuela/relatorios/gerador_relatorio.py
import os
import datetime

class GeradorRelatorio:
    """
    Módulo Avançado de Geração de Relatórios.
    Gera reports formatados profissionais com seções, tabelas ASCII e sumários executivos.
    """
    
    def __init__(self, caminho_saida="relatorios_gerados/Relatorio_Final_Simulacao_Completo.txt"):
        self.caminho = caminho_saida
        self.linhas = []
        self._iniciar_header()
        
    def _iniciar_header(self):
        agora = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.linhas.append("="*80)
        self.linhas.append(" RELATÓRIO TÉCNICO INTEGRADO: PETRÓLEO VENEZUELA v2.0".center(80))
        self.linhas.append("="*80)
        self.linhas.append(f"Data de Geração: {agora}")
        self.linhas.append(f"Autor: Luiz Tiago Wilcke")
        self.linhas.append("-" * 80 + "\n")
        
    def adicionar_secao(self, titulo):
        self.linhas.append("\n")
        self.linhas.append("#" * 80)
        self.linhas.append(f" {titulo.upper()}")
        self.linhas.append("#" * 80 + "\n")
        
    def adicionar_subsecao(self, subtitulo):
        self.linhas.append(f"\n--- {subtitulo} ---")
        
    def adicionar_paragrafo(self, texto):
        # Quebra de linha simples para formatação
        import textwrap
        wrapped = textwrap.fill(texto, width=80)
        self.linhas.append(wrapped + "\n")
        
    def adicionar_tabela_chave_valor(self, dados_dict):
        """Formata um dicionário como tabela alinhada."""
        self.linhas.append("-" * 60)
        for k, v in dados_dict.items():
            k_str = str(k)
            v_str = str(v) 
            # Tentar formatar números
            if isinstance(v, float):
                v_str = f"{v:,.2f}"
            self.linhas.append(f"{k_str:<40} | {v_str:>15}")
        self.linhas.append("-" * 60 + "\n")
        
    def adicionar_lista(self, lista_itens):
        for item in lista_itens:
            self.linhas.append(f"  * {item}")
        self.linhas.append("")

    def salvar(self):
        try:
            with open(self.caminho, "w", encoding="utf-8") as f:
                f.write("\n".join(self.linhas))
            print(f"Relatório salvo com sucesso em: {self.caminho}")
        except Exception as e:
            print(f"Erro ao salvar relatório: {e}")
