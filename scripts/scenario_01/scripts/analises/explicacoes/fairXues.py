import pandas as pd
import matplotlib.pyplot as plt
import os

# Configurações de estilo para tese (Preto e Branco/Escala de cinza amigável)
plt.style.use('seaborn-v0_8-whitegrid')
ALGORITHMS = ['MAXCI', 'PF', 'RBAH', 'GRABA']
UE_COUNTS = [1, 10, 30, 50, 100, 200]
BASE_DIR = "Simulations_Results"

def plot_fairness_comparison():
    plt.figure(figsize=(10, 6))
    markers = ['o', 's', '^', 'D']
    
    for i, algo in enumerate(ALGORITHMS):
        jain_means = []
        for num_ues in UE_COUNTS:
            # Seleciona um experimento representativo para cada contagem de UE
            # (Ex: Exp 1 para 1 UE, Exp 13 para 10 UEs, etc.)
            exp_id = (UE_COUNTS.index(num_ues) * 12) + 1
            path = os.path.join(BASE_DIR, algo, f"Scenario_1_Experiment_{exp_id}", "data_experiments.csv")
            
            if os.path.exists(path):
                df = pd.read_csv(path)
                jain_means.append(df['jainFairnessIndex'].mean())
            else:
                jain_means.append(None)
        
        plt.plot(UE_COUNTS, jain_means, label=algo, marker=markers[i], linewidth=2)

    plt.title("Jain's Fairness Index vs. System Load (Number of UEs)", fontsize=14)
    plt.xlabel("Number of User Equipments (UEs)", fontsize=12)
    plt.ylabel("Jain's Fairness Index (0 to 1)", fontsize=12)
    plt.ylim(0, 1.1)
    plt.legend()
    plt.grid(True, linestyle='--')
    plt.savefig("jain_fairness_analysis.png", dpi=300)
    plt.show()

if __name__ == "__main__":
    plot_fairness_comparison()