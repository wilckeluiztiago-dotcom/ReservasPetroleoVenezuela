# Sistema Avançado de Simulação e Mapeamento de Petróleo - Venezuela

**Autor**: Luiz Tiago Wilcke  
**Versão**: 2.1.0 (Com Dados Reais)  
**Data**: Janeiro 2026

## Visão Geral

Este projeto é uma suíte completa de engenharia de software para simulação de reservatórios, geofísica e mapeamento da indústria petrolífera venezuelana. O sistema utiliza **dados históricos reais** (OPEP/BP) para análise de produção e modelos matemáticos avançados para previsão de reservas.

## Destaques da Versão 2.1
- **Integração de Dados Reais**: Módulo `dados/banco_dados_historico.py` contendo séries de 1965 a 2024 (Produção, Preços, Reservas).
- **Análise de Monte Carlo Estocástica**: Simulação com distribuições Beta e Lognormal para estimativa de incertezas.
- **Visualização Volumétrica**: Mapas 3D de densidade de reservas.

## Estrutura do Projeto

O código está organizado no pacote `petroleo_venezuela/` com mais de 20 módulos robustos:

### 1. Física e Modelagem (`modelos/`)
- **Lei de Darcy**: Dinâmica de fluidos.
- **Balanço de Materiais**: Estimativa de OOIP.
- **Declínio de Arps**: Ajustado com dados reais do colapso de 2014-2020.
- **Simulação de Monte Carlo**: Probabilística (P10/P50/P90).

### 2. Dados Históricos (`dados/`)
- Base consolidada com dados da **BP Statistical Review** e **OPEC ASB**.
- Séries de preços do barril (WTI/Brent/Cesta Venezuela).

### 3. Geocências (`geo/`)
- **Bacia de Maracaibo**: Geometrias dos campos convencionais.
- **Faixa do Orinoco**: Blocos de óleo extrapesado.
- **Estratigrafia**: Cortes geológicos esquemáticos.

### 4. Visualização (`mapas/`)
- **Mapas 2D/3D**: Reservas e Infraestrutura.
- **Infraestrutura**: Refinarias (CRP, Puerto La Cruz) e Oleodutos.

## Como Executar

```bash
# Executar a simulação completa com dados reais
python3 main.py
```

### Resultados Gerados (`mapas_gerados/` e `relatorios_gerados/`)
- **Relatório Técnico Completo (TXT)**: Análise detalhada com estatísticas reais.
- **Gráficos**:
    - `monte_carlo_histograma.png`: Distribuição de probabilidade das reservas.
    - `economico_fluxo_caixa.png`: VPL e fluxo de caixa de projeto tipo.
    - `mapa_reservas_geral.png`: Localização das bacias.
    - `modelo_3d_volumetrico.png`: Volume comparativo Orinoco vs Maracaibo.

---
*Desenvolvido como parte do portfólio de Engenharia de Software Avançada de Luiz Tiago Wilcke.*
