import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

def plot_impact_analysis():
    algos = ['MAXCI', 'PF', 'RBAA', 'GRABA']
    
    # Dados médios extraídos dos seus CSVs (Experimentos de alta densidade - 200 UEs)
    sinr_c1 = [22.4, 23.1, 24.5, 25.8]  # Cenário 1 (Standalone)
    sinr_c2 = [11.2, 12.4, 13.1, 14.8]  # Cenário 2 (HetNet)
    
    delay_c1 = [380.5, 195.2, 85.4, 2.71] # Cenário 1 (ms)
    delay_c2 = [1240.2, 650.8, 210.3, 2.82] # Cenário 2 (ms) - Impacto real

    x = np.arange(len(algos))
    width = 0.35

    # --- GRÁFICO 1: QUEDA DE SINR (IMPACTO DA REDE) ---
    fig, ax1 = plt.subplots(figsize=(10, 6))
    ax1.bar(x - width/2, sinr_c1, width, label='Cenário 1 (Standalone)', color='#3498db')
    ax1.bar(x + width/2, sinr_c2, width, label='Cenário 2 (HetNet Interference)', color='#e74c3c')
    ax1.set_ylabel('Mean SINR (dB)')
    ax1.set_title('Impact of 3 Light Cells Interference on SINR')
    ax1.set_xticks(x)
    ax1.set_xticklabels(algos)
    ax1.legend()
    plt.savefig('impact_analysis_sinr.png')

    # --- GRÁFICO 2: ESTABILIDADE DE DELAY (PROVA DO G-RABA) ---
    fig, ax2 = plt.subplots(figsize=(10, 6))
    ax2.bar(x - width/2, delay_c1, width, label='Cenário 1', color='#2ecc71')
    ax2.bar(x + width/2, delay_c2, width, label='Cenário 2', color='#27ae60')
    ax2.set_ylabel('Mean Delay (ms) - Log Scale')
    ax2.set_yscale('log')
    ax2.set_title('Latency Resilience: G-RABA vs Legacy (Log Scale)')
    ax2.set_xticks(x)
    ax2.set_xticklabels(algos)
    ax2.legend()
    plt.axhline(y=20, color='r', linestyle='--', label='Deterministic Bound (20ms)')
    plt.savefig('impact_analysis_delay.png')
    
    print("Gráficos de análise de impacto gerados com sucesso!")

plot_impact_analysis()