# petroleo_venezuela/mapas/corte_geologico.py
import matplotlib.pyplot as plt
import matplotlib.patches as patches

class CorteGeologico:
    
    def gerar_perfil_estratigrafico(self, caminho_saida, bacia="Orinoco"):
        """
        Gera uma representação esquemática das camadas do subsolo.
        """
        fig, ax = plt.subplots(figsize=(10, 8))
        
        ax.set_ylim(-3000, 0) # Profundidade em metros (negativo)
        ax.set_xlim(0, 100)   # Largura arbitrária (%)
        
        camadas = []
        if bacia == "Orinoco":
            # Camadas típicas da FPO
            camadas = [
                {"nome": "Superfície / Solo", "topo": 0, "base": -50, "cor": "#8B4513"},
                {"nome": "Formação Las Piedras", "topo": -50, "base": -300, "cor": "#DEB887"},
                {"nome": "Formação Freites (Selo)", "topo": -300, "base": -800, "cor": "#708090"},
                {"nome": "Formação Oficina (Reservatório)", "topo": -800, "base": -1500, "cor": "#2F4F4F", "hatch": "oo"},
                {"nome": "Embasamento Ígneo", "topo": -1500, "base": -3000, "cor": "#A9A9A9"}
            ]
            titulo = "Perfil Estratigráfico Típico - Faixa do Orinoco"
        else:
            # Maracaibo
            camadas = [
                {"nome": "Lago/Sedimentos Recentes", "topo": 0, "base": -100, "cor": "#ADD8E6"},
                {"nome": "Formação Lagunillas", "topo": -100, "base": -1000, "cor": "#F4A460"},
                {"nome": "Formação La Rosa", "topo": -1000, "base": -1200, "cor": "#CD853F"},
                {"nome": "Formação Misoa (Reservatório Eoceno)", "topo": -1200, "base": -2000, "cor": "#8B0000", "hatch": "//"},
                {"nome": "Formação Guasare", "topo": -2000, "base": -2500, "cor": "#808080"}
            ]
            titulo = "Perfil Estratigráfico Típico - Bacia de Maracaibo"
            
        # Desenhar retângulos para cada camada
        for camada in camadas:
            altura = camada["topo"] - camada["base"]
            rect = patches.Rectangle((0, camada["base"]), 100, altura, 
                                     linewidth=1, edgecolor='black', facecolor=camada["cor"], hatch=camada.get("hatch"))
            ax.add_patch(rect)
            
            # Texto no meio da camada
            meio = (camada["topo"] + camada["base"]) / 2
            ax.text(50, meio, camada["nome"], ha='center', va='center', fontsize=10, 
                    color='white' if camada["cor"] in ["#2F4F4F", "#8B0000"] else 'black', fontweight='bold')
            
        ax.set_title(titulo, fontsize=14)
        ax.set_ylabel("Profundidade (metros)")
        ax.set_xlabel("Extensão Lateral (Esquemático)")
        ax.grid(True, axis='y', linestyle='--', alpha=0.5)
        
        plt.savefig(caminho_saida, dpi=300)
        plt.close()
        print(f"Corte Geológico gerado: {caminho_saida}")
