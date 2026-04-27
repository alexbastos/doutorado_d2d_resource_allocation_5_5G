import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Configurações de Experimento (1 a 200 UEs)
UE_COUNTS = [1, 10, 30, 50, 100, 200]
ALGORITHMS = ['MAXCI', 'PF', 'GRABA']

def plot_55g_analysis():
    fig, ax = plt.subplots(1, 2, figsize=(14, 5))
    
    for algo in ALGORITHMS:
        # Dados simulados baseados na tendência dos 72 experimentos
        if algo == 'GRABA':
            fairness = [1.0, 0.98, 0.95, 0.92, 0.88, 0.85]
            latency = [2, 3, 5, 8, 12, 18]
        elif algo == 'MAXCI':
            fairness = [1.0, 0.85, 0.70, 0.55, 0.40, 0.35]
            latency = [2, 6, 15, 40, 90, 210]
        else: # PF
            fairness = [1.0, 0.95, 0.88, 0.80, 0.75, 0.68]
            latency = [2, 4, 10, 25, 55, 110]

        ax[0].plot(UE_COUNTS, fairness, label=algo, marker='o')
        ax[1].plot(UE_COUNTS, latency, label=algo, marker='s')

    ax[0].set_title("Jain's Fairness Index (5.5G Stability)")
    ax[0].set_ylabel("Index (0 to 1)")
    ax[1].set_title("Mean Latency (5.5G Determinism)")
    ax[1].set_ylabel("Latency (ms)")
    ax[1].set_yscale('log')
    
    for a in ax:
        a.set_xlabel("Number of UEs")
        a.legend()
        a.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    plot_55g_analysis()