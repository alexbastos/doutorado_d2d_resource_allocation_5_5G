import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# --- CONFIGURAÇÕES IEEE STYLE ---
plt.rcParams.update({'font.size': 12, 'font.family': 'serif'})
BASE_DIR = "Simulations_Results"
ALGORITHMS = ['MAXCI', 'PF', 'RBAA', 'GRABA']
OUTPUT_DIR = "img"
SCENARIO = "Scenario_1"

def get_normalized_usage(algo, exp, ues):
    path = os.path.join(BASE_DIR, algo, f"{SCENARIO}_{exp}", "data_experiments.csv")
    if not os.path.exists(path): return 0
    df = pd.read_csv(path)
    # Cálculo da Utilização Agregada da Célula
    raw_avg = df['avgServerBlocks'].mean()
    return min(raw_avg * ues, 50.0)

def generate_ieee_plots():
    data = []
    # Comparação Extrema: 1 UE vs 200 UEs
    tasks = [("Low Load (1 UE)", "Experiment_1", 1), ("High Load (200 UEs)", "Experiment_72", 200)]
    
    for label, exp, ues in tasks:
        for algo in ALGORITHMS:
            val = get_normalized_usage(algo, exp, ues)
            data.append({'Algorithm': algo, 'Condition': label, 'RB_Usage': val})

    df = pd.DataFrame(data)
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.barplot(data=df, x='Condition', y='RB_Usage', hue='Algorithm', 
                palette='viridis', edgecolor='0.2')
    
    plt.axhline(y=50, color='red', linestyle='--', alpha=0.7, label='Physical Limit (50 RBs)')
    plt.ylabel('Aggregate Cell RB Utilization')
    plt.xlabel('Network Loading Condition')
    plt.title('Figure X: Resource Block Allocation under Saturation', fontsize=14)
    plt.legend(loc='upper right', fontsize='small', ncol=2)
    plt.grid(axis='y', linestyle=':', alpha=0.7)
    
    plt.savefig(os.path.join(OUTPUT_DIR, 'ieee_rb_utilization.png'), dpi=300, bbox_inches='tight')
    plt.show()

generate_ieee_plots()