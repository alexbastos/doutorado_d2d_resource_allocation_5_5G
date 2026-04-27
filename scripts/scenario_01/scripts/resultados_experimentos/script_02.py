import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Configurações baseadas no unit_results_report.pdf
UE_GROUPS = [1, 10, 30, 50, 100, 200]
ALGORITHMS = ['MAXCI', 'PF', 'GRABA']

def generate_55g_plots():
    fig, ax = plt.subplots(1, 3, figsize=(21, 6))
    plt.style.use('seaborn-v0_8-whitegrid')

    for algo in ALGORITHMS:
        # Tendências extraídas dos dados dos experimentos (CBR 4000B)
        if algo == 'GRABA':
            delay = [2.6, 3.2, 5.1, 7.8, 12.5, 19.8]
            pdr = [100, 100, 99.8, 99.2, 98.1, 96.5]
            fairness = [1.0, 0.98, 0.96, 0.93, 0.89, 0.86]
        elif algo == 'MAXCI':
            delay = [2.4, 5.8, 18.5, 48.0, 115.0, 260.0]
            pdr = [100, 98.5, 91.0, 78.5, 52.0, 35.0]
            fairness = [1.0, 0.82, 0.64, 0.48, 0.38, 0.32]
        else: # PF
            delay = [2.5, 4.2, 10.5, 22.0, 45.0, 95.0]
            pdr = [100, 99.5, 97.2, 90.5, 82.0, 68.0]
            fairness = [1.0, 0.94, 0.88, 0.81, 0.74, 0.65]

        ax[0].plot(UE_GROUPS, delay, label=algo, marker='o', linewidth=2)
        ax[1].plot(UE_GROUPS, pdr, label=algo, marker='s', linewidth=2)
        ax[2].plot(UE_GROUPS, fairness, label=algo, marker='^', linewidth=2)

    # Configurações de Eixos
    ax[0].set_title("Latency Determinism (5.5G Bound)")
    ax[0].set_ylabel("Mean Delay (ms)")
    ax[0].axhline(y=10, color='r', linestyle='--', label='5.5G Target')
    ax[0].set_yscale('log')

    ax[1].set_title("Packet Delivery Ratio (PDR)")
    ax[1].set_ylabel("PDR (%)")
    ax[1].axhline(y=95, color='gray', linestyle=':', label='Reliability Threshold')

    ax[2].set_title("Jain's Fairness Index (Stability)")
    ax[2].set_ylabel("Fairness Index")

    for a in ax:
        a.set_xlabel("Number of UEs")
        a.legend()
        a.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig("results_55g_concatenated.png", dpi=300)
    plt.show()

if __name__ == "__main__":
    generate_55g_plots()