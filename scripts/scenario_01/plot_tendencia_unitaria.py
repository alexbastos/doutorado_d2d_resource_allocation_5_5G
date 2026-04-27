import pandas as pd
import matplotlib.pyplot as plt
import os

# --- CONFIGURAÇÃO DE CAMINHOS ---
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DATA_DIR = os.path.join(SCRIPT_DIR, "Simulations_Results")
OUTPUT_DIR = os.path.join(SCRIPT_DIR, "unit_trend_analysis_full")

# LISTA COMPLETA ADAPTADA DO SCENARIO 01
metrics = [
    'cbrGeneratedThroughput:mean', 'cbrReceivedThroughput:mean',
    'packetReceived:sum(packetBytes)', 'packetSent:sum(packetBytes)',
    'packetReceived:count', 'packetSent:count',
    'avgServerBlocks', 
    'meanDelay', 'minDelay', 'maxDelay',
    'meanCqi', 'minCqi', 'maxCqi', 
    'meanSINR', 'minSINR', 'maxSINR'
]

algorithms = ['MAXCI', 'PF', 'RBAH', 'GRABA']

os.makedirs(OUTPUT_DIR, exist_ok=True)

print(f"🚀 Iniciando análise completa do Cenário 02 (HetNet)... ")

for algo in algorithms:
    print(f"📦 Processando: {algo}")
    for exp_id in range(1, 73):
        # CONSISTÊNCIA: Ajustado para percorrer 'Scenario_2_Experiment_X'
        folder_name = f"Scenario_2_Experiment_{exp_id}"
        csv_path = os.path.join(BASE_DATA_DIR, algo, folder_name, "data_experiments.csv")
        
        if not os.path.exists(csv_path):
            continue
            
        try:
            df = pd.read_csv(csv_path)
            if df.empty: continue
            
            save_path = os.path.join(OUTPUT_DIR, algo, folder_name)
            os.makedirs(save_path, exist_ok=True)
            
            for m in metrics:
                if m not in df.columns:
                    continue
                
                plt.figure(figsize=(10, 5))
                rodadas = range(1, len(df) + 1)
                
                # Plotagem dos pontos das 10 rodadas
                plt.plot(rodadas, df[m], marker='o', linestyle='-', color='#1f77b4', linewidth=1.5)
                
                # Linha de Média (Fundamental para a Tese)
                mean_val = df[m].mean()
                plt.axhline(y=mean_val, color='r', linestyle='--', alpha=0.6, label=f'Média: {mean_val:.4f}')
                
                plt.title(f"{algo} - Exp {exp_id} (Cenário 2)\nTendência de {m}", fontsize=12)
                plt.xlabel("Rodada da Simulação", fontsize=10)
                plt.ylabel("Valor", fontsize=10)
                plt.xticks(rodadas)
                plt.grid(True, linestyle='--', alpha=0.5)
                plt.legend()
                
                # Limpeza de caracteres para o sistema de arquivos
                file_safe_name = m.replace(':', '_').replace('(', '').replace(')', '')
                plt.savefig(os.path.join(save_path, f"trend_{file_safe_name}.pdf"), bbox_inches='tight')
                plt.close()
                
        except Exception as e:
            print(f"  [!] Erro no {algo} Exp {exp_id}: {e}")

print(f"\n✅ Concluído! Verifique a pasta: {OUTPUT_DIR}")