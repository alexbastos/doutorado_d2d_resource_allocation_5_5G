import pandas as pd
import matplotlib.pyplot as plt
import os

# Configuração de caminhos
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DATA_DIR = os.path.join(SCRIPT_DIR, "Simulations_Results")
OUTPUT_DIR = os.path.join(SCRIPT_DIR, "unit_trend_analysis_full")

# Lista CORRIGIDA (Verifique se no seu CSV é 'avgServerBlocks' ou 'avgServerBlocks:mean')
metrics = [
    'cbrGeneratedThroughput:mean', 'cbrReceivedThroughput:mean',
    'packetReceived:sum(packetBytes)', 'packetSent:sum(packetBytes)',
    'packetReceived:count', 'packetSent:count',
    'avgServerBlocks',  # CORRIGIDO: Removido o 'ed' e 'Ul' conforme padrão Simu5G
    'meanDelay', 'minDelay', 'maxDelay',
    'meanCqi', 'minCqi', 'maxCqi', 'meanSINR', 'minSINR', 'maxSINR'
]

algorithms = ['MAXCI', 'PF', 'RBAA', 'GRABA']

os.makedirs(OUTPUT_DIR, exist_ok=True)

print(f"Iniciando análise de tendência para as {len(metrics)} métricas...")

for algo in algorithms:
    print(f"Processando algoritmo: {algo}")
    for exp_id in range(1, 73):
        csv_path = os.path.join(BASE_DATA_DIR, algo, f"Scenario_1_Experiment_{exp_id}", "data_experiments.csv")
        
        if not os.path.exists(csv_path):
            continue
            
        try:
            df = pd.read_csv(csv_path)
            if df.empty:
                continue
            
            # DICA: Se você quiser ver quais colunas REALMENTE existem no seu CSV, 
            # descomente a linha abaixo uma única vez:
            # print(f"Colunas disponíveis: {df.columns.tolist()}")
            
            save_path = os.path.join(OUTPUT_DIR, algo, f"Experiment_{exp_id}")
            os.makedirs(save_path, exist_ok=True)
            
            for m in metrics:
                if m not in df.columns:
                    # Se for uma métrica essencial e não achar, avisa no console
                    if 'Blocks' in m:
                        print(f"  [AVISO] Métrica {m} não encontrada no CSV do {algo} Exp {exp_id}")
                    continue
                
                plt.figure(figsize=(10, 5))
                rodadas = range(1, len(df) + 1)
                plt.plot(rodadas, df[m], marker='o', linestyle='-', color='#1f77b4', linewidth=1.5, markersize=6)
                
                mean_val = df[m].mean()
                plt.axhline(y=mean_val, color='r', linestyle='--', alpha=0.6, label=f'Média: {mean_val:.4f}')
                
                plt.title(f"{algo} - Exp {exp_id}\nTendência de {m}", fontsize=12)
                plt.xlabel("Rodada da Simulação", fontsize=10)
                plt.ylabel("Valor da Métrica", fontsize=10)
                plt.xticks(rodadas)
                plt.grid(True, which='both', linestyle='--', alpha=0.5)
                plt.legend()
                
                file_safe_name = m.replace(':', '_').replace('(', '').replace(')', '')
                plt.savefig(os.path.join(save_path, f"trend_{file_safe_name}.pdf"), bbox_inches='tight')
                plt.close()
                
        except Exception as e:
            print(f"Erro ao processar {algo} Exp {exp_id}: {e}")

print(f"\nConcluído! Verifique a pasta: {OUTPUT_DIR}")