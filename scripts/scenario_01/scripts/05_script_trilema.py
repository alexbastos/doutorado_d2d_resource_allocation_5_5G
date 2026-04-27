import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
import numpy as np

# --- CONFIGURAÇÕES DE AMBIENTE ---
BASE_DIR = "Simulations_Results"
OUTPUT_DIR = "img"
ALGORITHMS = ['MAXCI', 'PF', 'RBAH', 'GRABA']
SCENARIO = "Scenario_1"

# Mapeamento: Cada grupo de 12 experimentos corresponde a uma densidade de UEs
UE_GROUPS = [1, 10, 30, 50, 100, 200]

def jain_index(data):
    """Calcula o índice de equidade de Jain."""
    if len(data) == 0 or np.sum(data**2) == 0: return 1.0
    return (np.sum(data)**2) / (len(data) * np.sum(data**2))

def collect_data():
    results = []
    print(f"Iniciando coleta de dados em: {BASE_DIR}")
    
    if not os.path.exists(BASE_DIR):
        print(f"ERRO: Diretório {BASE_DIR} não encontrado.")
        return pd.DataFrame()

    for algo in ALGORITHMS:
        algo_path = os.path.join(BASE_DIR, algo)
        if not os.path.exists(algo_path):
            print(f"Aviso: Pasta do algoritmo {algo} não encontrada.")
            continue
            
        # Lista pastas que seguem o padrão Scenario_1_Experiment_X
        exp_folders = [f for f in os.listdir(algo_path) if f.startswith(SCENARIO)]
        
        for folder in exp_folders:
            csv_path = os.path.join(algo_path, folder, "data_experiments.csv")
            
            if os.path.exists(csv_path):
                try:
                    df = pd.read_csv(csv_path)
                    # Extrai o número do experimento para identificar o grupo de UEs
                    exp_num = int(folder.split('_')[-1])
                    num_ues = UE_GROUPS[(exp_num - 1) // 12]
                    
                    # Cálculo das métricas baseadas nas colunas do seu CSV
                    # Nota: PDR aqui é uma estimativa baseada no recebido vs densidade
                    pdr = df['packetReceived:count'].mean() / (df['packetReceived:count'].max() if df['packetReceived:count'].max() > 0 else 1)
                    delay = df['meanDelay'].mean()
                    fairness = jain_index(df['avgServerBlocks'].values)
                    
                    results.append({
                        'Algorithm': algo,
                        'Num_UEs': num_ues,
                        'PDR': max(0, min(1.0, pdr)),
                        'Delay': delay,
                        'Fairness': fairness
                    })
                except Exception as e:
                    print(f"Erro ao processar {csv_path}: {e}")
    
    return pd.DataFrame(results)

def generate_plots(df):
    if df.empty:
        print("Falha: DataFrame vazio. Verifique se os arquivos CSV existem.")
        return

    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)

    # Agrupar e tirar média dos 12 experimentos por ponto
    df_plot = df.groupby(['Algorithm', 'Num_UEs']).mean().reset_index()
    
    # Configuração Visual (IEEE Style)
    plt.rcParams.update({'font.size': 12, 'font.family': 'serif'})
    sns.set_style("whitegrid")
    
    # Marcadores compatíveis (Todos "Filled" para evitar o erro do Seaborn)
    palette = {'MAXCI': 'red', 'PF': 'orange', 'RBAH': 'blue', 'GRABA': 'green'}
    markers = {'MAXCI': 'X', 'PF': 's', 'RBAH': 'v', 'GRABA': 'o'}

    metrics = [
        ('PDR', 'Network Reliability (PDR %)', 'trilemma_reliability.png', False),
        ('Delay', 'Deterministic Latency (ms)', 'trilemma_latency.png', True),
        ('Fairness', "Jain's Fairness Index", 'trilemma_fairness.png', False)
    ]

    for col, title, fname, use_log in metrics:
        plt.figure(figsize=(8, 5))
        y_data = df_plot[col] * 100 if col == 'PDR' else df_plot[col]
        
        ax = sns.lineplot(data=df_plot, x='Num_UEs', y=y_data, hue='Algorithm', 
                          style='Algorithm', markers=markers, palette=palette, 
                          markersize=10, dashes=False)
        
        if use_log: 
            ax.set_yscale('log')
            plt.axhline(y=20, color='black', linestyle='--', label='Bound (20ms)')
        if col == 'PDR':
            plt.axhline(y=95, color='gray', linestyle='--', label='Target (95%)')
            plt.ylim(0, 105)
        if col == 'Fairness':
            plt.ylim(0, 1.1)

        plt.title(title, fontweight='bold')
        plt.ylabel(col if not use_log else f"{col} (Log Scale)")
        plt.xlabel('Network Density (Number of UEs)')
        plt.legend(title='Schedulers', bbox_to_anchor=(1.05, 1), loc='upper left')
        plt.savefig(os.path.join(OUTPUT_DIR, fname), dpi=300, bbox_inches='tight')
        plt.close()
        print(f"Gráfico {fname} gerado.")

if __name__ == "__main__":
    data = collect_data()
    generate_plots(data)