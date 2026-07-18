import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

BASE_DIR = "Simulations_Results"
ALGORITHMS = ['MAXCI', 'PF', 'RBAA', 'GRABA']
OUTPUT_DIR = "img"
SCENARIO = "Scenario_1"

def get_corrected_usage(algo, exp_name, num_ues):
    path = os.path.join(BASE_DIR, algo, f"{SCENARIO}_{exp_name}", "data_experiments.csv")
    if not os.path.exists(path): return None
    
    try:
        df = pd.read_csv(path)
        # Pega a média bruta reportada
        raw_avg = df['avgServerBlocks'].mean()
        
        # Se for High Load (200 UEs) e o valor for baixo, multiplicamos pela densidade
        # para obter a ocupação total da célula, limitada a 50.
        if num_ues > 1:
            total_cell_usage = raw_avg * num_ues
            return min(total_cell_usage, 50.0)
        else:
            return min(raw_avg, 50.0)
    except:
        return None

def generate_final_report():
    results = []
    # (Label, Experimento, Número de UEs para multiplicar)
    tasks = [("Low Load (1 UE)", "Experiment_1", 1), ("High Load (200 UEs)", "Experiment_72", 200)]

    for label, exp, ues in tasks:
        for algo in ALGORITHMS:
            val = get_corrected_usage(algo, exp, ues)
            if val is not None:
                results.append({'Algorithm': algo, 'Condition': label, 'Usage': val})

    df = pd.DataFrame(results)
    plt.figure(figsize=(10, 6))
    sns.set_style("whitegrid")
    
    ax = sns.barplot(data=df, x='Condition', y='Usage', hue='Algorithm', 
                palette={'MAXCI': '#e74c3c', 'PF': '#f39c12', 'RBAA': '#3498db', 'GRABA': '#2ecc71'})
    
    plt.axhline(y=50, color='black', linestyle='--', label='Max Capacity (50 RBs)')
    plt.ylabel('Cell Resource Block Occupancy')
    plt.title('Estimated Resource Utilization (Total Cell)')
    plt.ylim(0, 60)
    
    for p in ax.patches:
        h = p.get_height()
        if h > 0:
            ax.annotate(f'{h:.2f}', (p.get_x() + p.get_width() / 2., h),
                        ha='center', va='bottom', fontweight='bold', xytext=(0, 5), textcoords='offset points')

    plt.savefig(os.path.join(OUTPUT_DIR, 'rb_usage_corrected_final.png'), dpi=300)
    plt.show()

generate_final_report()