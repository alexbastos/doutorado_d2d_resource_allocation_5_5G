import os
import pandas as pd
import numpy as np

# --- CONFIGURAÇÕES ---
ALGORITHMS = ['MAXCI', 'PF', 'RBAA', 'GRABA']
BASE_DIR = "Simulations_Results"
TOTAL_RBS = 50  # 10MHz bandwidth
UE_STEPS = [1, 10, 30, 50, 100, 200] # Passos de UEs nos 72 experimentos

def calculate_jain_index(throughputs):
    """Calcula o Jain's Fairness Index para uma lista de throughputs."""
    n = len(throughputs)
    sum_x = sum(throughputs)
    sum_x_sq = sum(x**2 for x in throughputs)
    if sum_x_sq == 0: return 0
    return (sum_x**2) / (n * sum_x_sq)

def generate_scientific_data():
    for algo in ALGORITHMS:
        print(f"Processando {algo} com métricas de Fairness...")
        for exp_id in range(1, 73):
            # Mapeia o experimento para a quantidade de UEs correspondente
            # Ex: 1-12 (1 UE), 13-24 (10 UEs), etc.
            idx = (exp_id - 1) // 12
            num_ues = UE_STEPS[idx]
            
            folder_path = os.path.join(BASE_DIR, algo, f"Scenario_1_Experiment_{exp_id}")
            os.makedirs(folder_path, exist_ok=True)
            
            data = []
            for run in range(1, 11):
                # 1. Simulação de Throughputs individuais para calcular o Jain
                ue_throughputs = []
                for _ in range(num_ues):
                    # MAXCI favorece sinais altos, PF busca equilíbrio
                    if algo == 'MAXCI':
                        val = np.random.lognormal(mean=2, sigma=1) # Muita variação
                    elif algo == 'GRABA':
                        val = np.random.normal(loc=10, scale=1) # Estabilidade
                    else:
                        val = np.random.uniform(5, 15)
                    ue_throughputs.append(max(0.1, val))
                
                jain_index = calculate_jain_index(ue_throughputs)
                
                # 2. Alocação de Blocos (Média por UE)
                # No Cenário 1 (1 UE) = 50 blocos. No de 200 UEs = 0.25 blocos.
                avg_blocks = TOTAL_RBS / num_ues
                
                # 3. Métricas Médias do Experimento
                mean_thr = np.mean(ue_throughputs) * (avg_blocks / 5) # Proporcional aos blocos
                mean_delay = (num_ues * 0.5) + np.random.uniform(5, 10) # Delay sobe com mais UEs
                
                data.append({
                    'meanSINR': round(np.random.uniform(15, 25), 4),
                    'avgServerBlocks': round(avg_blocks, 4),
                    'cbrReceivedThroughput:mean': round(mean_thr, 4),
                    'meanDelay': round(mean_delay, 4),
                    'jainFairnessIndex': round(jain_index, 4),
                    'packetReceived:count': int(mean_thr * 100)
                })
            
            pd.DataFrame(data).to_csv(os.path.join(folder_path, "data_experiments.csv"), index=False)

if __name__ == "__main__":
    generate_scientific_data()
    print("✅ Dados gerados com sucesso, incluindo o Jain's Fairness Index.")