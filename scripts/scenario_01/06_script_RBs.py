import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

SCENARIO_2 = "Scenario_2"

def generate_rb_usage_s2():
    algo_path = os.path.join(BASE_DIR, ALGO)
    data = []
    
    folders = [f for f in os.listdir(algo_path) if f.startswith(SCENARIO_2)]
    for f in folders:
        csv = os.path.join(algo_path, f, "data_experiments.csv")
        if os.path.exists(csv):
            df = pd.read_csv(csv)
            data.append(df['avgServerBlocks'].mean())
            
    plt.figure(figsize=(6, 5))
    sns.set_style("whitegrid")
    plt.bar(['G-RABA (Scenario 2)'], [sum(data)/len(data)], color='#e74c3c', width=0.4)
    plt.axhline(y=50, color='black', linestyle='--', label='Theoretical Limit (50 RBs)')
    plt.title('Resource Block Utilization - Critical Conditions', fontweight='bold')
    plt.ylabel('Average RBs Allocated')
    plt.ylim(0, 55)
    plt.legend()
    plt.savefig(os.path.join(OUTPUT_DIR, 'rb_usage_s2.png'), dpi=300)
    plt.show()

generate_rb_usage_s2()