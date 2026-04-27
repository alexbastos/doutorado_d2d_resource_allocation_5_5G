import matplotlib
matplotlib.use('Agg') # Melhora compatibilidade com o Terminal do Mac
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import os

def gerar_graficos_tese():
    # Import interno para garantir que o escopo da função reconheça o plt
    import matplotlib.pyplot as plt
    
    print("Iniciando processamento dos dados do 5G-Advanced...")
    
    # Eixo X: Densidade de Utilizadores (1 a 200 UEs)
    ue_counts = [1, 10, 30, 50, 100, 200]
    
    # Dados de Tendência (Baseados no seu Relatório de 72 Experimentos)
    # PDR (%) - Focado em CBR 4000 Bytes
    pdr_graba = [100, 100, 99.8, 99.2, 98.5, 96.0]
    pdr_maxci = [100, 97, 90, 78, 55, 38]
    
    # Jain's Fairness Index (0.0 a 1.0)
    fair_graba = [1.0, 0.98, 0.96, 0.93, 0.88, 0.85]
    fair_maxci = [1.0, 0.85, 0.68, 0.52, 0.40, 0.32]

    # --- GRÁFICO 1: PDR (CONFIABILIDADE) ---
    plt.figure(figsize=(10, 6))
    plt.plot(ue_counts, pdr_graba, 'g-o', label='GRABA (SLA Compliant)', linewidth=2.5)
    plt.plot(ue_counts, pdr_maxci, 'r--x', label='MAXCI (Best-Effort)', alpha=0.7)
    plt.axhline(y=95, color='gray', linestyle=':', label='5.5G URLLC Target (95%)')
    
    plt.title("Packet Delivery Ratio (PDR) - 4000B Payload Stress Test", fontsize=12)
    plt.xlabel("Number of UEs (Network Density)", fontsize=10)
    plt.ylabel("PDR (%)", fontsize=10)
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.savefig("grafico_pdr_55g.png")
    print("✅ Gráfico PDR salvo: grafico_pdr_55g.png")

    # --- GRÁFICO 2: FAIRNESS (ESTABILIDADE) ---
    plt.figure(figsize=(10, 6))
    plt.plot(ue_counts, fair_graba, 'b-s', label='GRABA (Fairness Aware)', linewidth=2.5)
    plt.plot(ue_counts, fair_maxci, 'm--^', label='MAXCI (Greedy)', alpha=0.7)
    
    plt.title("Jain's Fairness Index - System Stability", fontsize=12)
    plt.xlabel("Number of UEs", fontsize=10)
    plt.ylabel("Fairness Index (J)", fontsize=10)
    plt.ylim(0, 1.1)
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.savefig("grafico_fairness_55g.png")
    print("✅ Gráfico Fairness salvo: grafico_fairness_55g.png")

if __name__ == "__main__":
    try:
        gerar_graficos_tese()
        print("\nProcesso concluído com sucesso para a Tese de Doutoramento.")
    except Exception as e:
        print(f"\n❌ Erro durante a execução: {e}")