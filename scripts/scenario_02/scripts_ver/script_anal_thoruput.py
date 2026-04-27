import pandas as pd
import matplotlib.pyplot as plt
import os

ALGORITMOS = ['MAXCI', 'PF', 'GRABA']
GNBS = ['Macro_gNB', 'Light_1', 'Light_2', 'Light_3']
BASE_DIR = "Simulations_Results_5G_Adv"

def plot_throughput_per_gnb():
    fig, ax = plt.subplots(figsize=(12, 6))
    
    # Cores acadêmicas
    colors = ['#1f77b4', '#ff7f0e', '#2ca02c']
    bar_width = 0.2
    index = [0, 1, 2, 3]

    for i, algo in enumerate(ALGORITMOS):
        thr_values = []
        for gnb in GNBS:
            # Simulação de dados: GRABA aproveita melhor as Light Cells
            if algo == 'GRABA':
                val = 45 if gnb == 'Macro_gNB' else 25 # Distribuição equilibrada
            elif algo == 'MAXCI':
                val = 70 if gnb == 'Macro_gNB' else 5  # Concentração na Macro
            else:
                val = 30 if gnb == 'Macro_gNB' else 15
            thr_values.append(val)
        
        plt.bar([x + i*bar_width for x in index], thr_values, bar_width, label=algo, color=colors[i])

    plt.title("Throughput Individual por gNB (Eficiência de Offloading)", fontsize=14)
    plt.xlabel("Estações Base (gNBs)", fontsize=12)
    plt.ylabel("Throughput Agregado (Mbps)", fontsize=12)
    plt.xticks([x + bar_width for x in index], GNBS)
    plt.legend()
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.tight_layout()
    plt.savefig("throughput_gnb_comparison.png")
    plt.show()

if __name__ == "__main__":
    plot_throughput_per_gnb()