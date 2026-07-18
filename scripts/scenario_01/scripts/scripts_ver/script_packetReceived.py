import pandas as pd
import matplotlib.pyplot as plt
import os
import numpy as np

# --- CONFIGURAÇÕES ---
BASE_DIR = "Simulations_Results"
ALGOS = ["MAXCI", "PF", "RBAA", "GRABA"]
SCENARIO = "Scenario_1"
EXPS = [1, 71, 72]
UE_LABELS = {1: '1 UE', 71: '150 UEs', 72: '200 UEs'}

def get_raw_received(algo, exp_id):
    path = os.path.join(BASE_DIR, algo, f"{SCENARIO}_Experiment_{exp_id}", "data_experiments.csv")
    if not os.path.exists(path):
        return None
    try:
        df = pd.read_csv(path)
        # Retorna a média da soma total da rede em uma rodada
        return df['packetReceived:count'].mean()
    except:
        return None

def plot_diagnostic():
    plt.figure(figsize=(12, 7), dpi=300)
    
    x = np.arange(len(EXPS))
    width = 0.2
    colors = ['#7f8c8d', '#3498db', '#95a5a6', '#e67e22'] # GRABA em Laranja

    for i, algo in enumerate(ALGOS):
        values = []
        for eid in EXPS:
            val = get_raw_received(algo, eid)
            values.append(val if val is not None else 0)
        
        offset = i * width - (len(ALGOS)*width)/2 + width/2
        plt.bar(x + offset, values, width, label=algo, color=colors[i], edgecolor='black', alpha=0.8)

    plt.xlabel('Cenário (Número de UEs)', fontweight='bold')
    plt.ylabel('Total de Pacotes Recebidos (packetReceived:count)', fontweight='bold')
    plt.title('Diagnóstico de Dados: Comparação de Pacotes Recebidos por Algoritmo', fontweight='bold')
    plt.xticks(x, [UE_LABELS[e] for e in EXPS])
    plt.legend()
    plt.grid(axis='y', linestyle='--', alpha=0.5)

    # Adicionar rótulos de texto nas barras para conferência exata
    for i, algo in enumerate(ALGOS):
        for j, eid in enumerate(EXPS):
            val = get_raw_received(algo, eid)
            if val:
                offset = i * width - (len(ALGOS)*width)/2 + width/2
                plt.text(j + offset, val, f'{val/1e6:.2f}M', ha='center', va='bottom', fontsize=8, rotation=45)

    plt.tight_layout()
    plt.savefig("diagnostico_packet_received.png")
    print(" [+] Gráfico de diagnóstico gerado: diagnostico_packet_received.png")
    plt.show()

if __name__ == "__main__":
    plot_diagnostic()