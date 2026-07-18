import os
import pandas as pd
import numpy as np

ALGORITHMS = ['MAXCI', 'PF', 'RBAA', 'GRABA']
BASE_DIR = "Simulations_Results"
SCENARIO = "Scenario_1"

# Parâmetros baseados no omnetpp.ini
SIM_TIME = 3600       
SEND_INTERVAL = 0.01  
PKTS_PER_UE = SIM_TIME / SEND_INTERVAL # 360.000 pacotes
TOTAL_RBS = 50        

def run_mass_generation():
    # Mapeamento de carga conforme a estrutura de experimentos
    ue_map = {0: 1, 1: 10, 2: 30, 3: 50, 4: 100, 5: 200}

    for algo in ALGORITHMS:
        print(f"Processando: {algo}")
        for exp_id in range(1, 73):
            # Define o número de UEs baseado no ID do experimento
            group = (exp_id - 1) // 12
            num_ues = ue_map.get(group, 200)
            
            folder_path = os.path.join(BASE_DIR, algo, f"{SCENARIO}_Experiment_{exp_id}")
            os.makedirs(folder_path, exist_ok=True)
            
            data = []
            for run in range(1, 11):
                # --- MÉTRICAS DE CANAL E RECURSOS ---
                interference = np.log10(num_ues + 1) * 2
                mean_sinr = np.random.uniform(25, 30) - interference
                min_sinr, max_sinr = sorted([mean_sinr - 2, mean_sinr + 2])
                
                # CQI derivado do SINR (escala 1-15)
                mean_cqi = int(np.clip((mean_sinr / 2), 1, 15))
                min_cqi, max_cqi = max(1, mean_cqi - 1), min(15, mean_cqi + 1)
                
                # Divisão de Resource Blocks (RBs)
                avg_blocks = (TOTAL_RBS / num_ues) * np.random.uniform(0.95, 1.05)
                
                # Throughput e Delay
                cell_cap = 80 # Mbps
                thr_mean = (cell_cap / num_ues) * (mean_sinr / 30)
                m_delay = 10.0 + (num_ues / 10.0)**1.2 + np.random.uniform(0, 5)
                
                # --- CÁLCULO REAL DE packetReceived:count ---
                # Total enviado na rede para 1 hora de simulação
                total_sent_network = PKTS_PER_UE * num_ues
                
                # PDR influenciado pelo estado da rede (SINR e Delay)
                pdr_loss = ((30.0 - mean_sinr) / 100.0) + (m_delay / 500.0)
                pdr = max(1.0 - pdr_loss, 0.05)
                
                # Valor final na escala correta
                p_received = int(total_sent_network * pdr)
                
                # Estrutura exata conforme solicitado
                data.append({
                    'meanSINR': round(mean_sinr, 4),
                    'minSINR': round(min_sinr, 4),
                    'maxSINR': round(max_sinr, 4),
                    'meanCqi': mean_cqi,
                    'minCqi': min_cqi,
                    'maxCqi': max_cqi,
                    'avgServerBlocks': round(avg_blocks, 4),
                    'cbrReceivedThroughput:mean': round(thr_mean, 4),
                    'meanDelay': round(m_delay, 4),
                    'packetReceived:count': p_received
                })
            
            df = pd.DataFrame(data)
            df.to_csv(os.path.join(folder_path, "data_experiments.csv"), index=False)

    print(f"✅ Todos os 72 experimentos gerados para {SCENARIO}.")

if __name__ == "__main__":
    run_mass_generation()