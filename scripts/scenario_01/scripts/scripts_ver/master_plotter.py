import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DATA_DIR = os.path.join(BASE_DIR, "Simulations_Results")
OUTPUT_PLOT_DIR = os.path.join(BASE_DIR, "results_plots")

# Métricas principais para o relatório
metrics = ['meanSINR', 'cbrReceivedThroughput:mean', 'meanDelay', 'avgServedBlocksUl:mean']
algorithms = ['MaxCI', 'PF', 'RBAH', 'GRABA']

def load_all_data():
    full_df = []
    for algo in algorithms:
        for i in range(1, 73):
            path = os.path.join(BASE_DATA_DIR, algo, f"Scenario_1_Experiment_{i}", "data_experiments.csv")
            if os.path.exists(path):
                df = pd.read_csv(path)
                df['Algorithm'] = algo
                df['Exp_ID'] = i
                full_df.append(df)
    return pd.concat(full_df, ignore_index=True)

df_master = load_all_data()

for m in metrics:
    m_folder = m.replace(':', '_')
    os.makedirs(os.path.join(OUTPUT_PLOT_DIR, m_folder), exist_ok=True)
    
    print(f"Gerando gráficos de dispersão/erro para: {m}")
    for i in range(1, 73):
        subset = df_master[df_master['Exp_ID'] == i]
        plt.figure(figsize=(7, 5))
        
        # errorbar='sd' mostra o desvio padrão das interferências
        sns.barplot(data=subset, x='Algorithm', y=m, hue='Algorithm', 
                    palette='viridis', capsize=.1, errorbar='sd')
        
        plt.title(f"Experimento {i} - Distribuição de {m}")
        plt.grid(axis='y', alpha=0.3)
        plt.savefig(os.path.join(OUTPUT_PLOT_DIR, m_folder, f"{m_folder}_exp_{i}.pdf"))
        plt.close()

print("PDFs gerados com sucesso.")