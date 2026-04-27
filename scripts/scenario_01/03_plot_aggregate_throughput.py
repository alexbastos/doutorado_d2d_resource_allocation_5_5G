import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# CONFIGURATION
SCENARIO = 'Scenario_2' 
ALGORITHMS = ['MAXCI', 'PF', 'RBAH', 'GRABA']
BASE_DIR = "Simulations_Results"
NUM_EXPERIMENTS = 72
UE_MAP = {group: ues for group, ues in enumerate([1, 10, 30, 50, 100, 200])}

def load_data():
    plot_data = []
    for algo in ALGORITHMS:
        for exp_id in range(1, NUM_EXPERIMENTS + 1):
            folder = f"{SCENARIO}_Experiment_{exp_id}"
            path = os.path.join(BASE_DIR, algo, folder, "data_experiments.csv")
            if os.path.exists(path):
                df = pd.read_csv(path)
                num_ues = UE_MAP[(exp_id - 1) // 12]
                agg_thr = df['cbrReceivedThroughput:mean'].mean() * num_ues
                plot_data.append({'Algorithm': algo, 'Num_UEs': num_ues, 'Agg_Throughput': agg_thr})
    return pd.DataFrame(plot_data)

def plot_thr(df):
    plt.figure(figsize=(10, 6))
    sns.set_style("whitegrid")
    df_g = df.groupby(['Num_UEs', 'Algorithm'])['Agg_Throughput'].mean().reset_index()
    ax = sns.lineplot(data=df_g, x='Num_UEs', y='Agg_Throughput', hue='Algorithm', 
                      style='Algorithm', markers=True, markersize=8, linewidth=2)
    ax.set_title(f'Aggregate Cell Throughput ({SCENARIO})', fontsize=14)
    ax.set_xlabel('Number of Users (UEs)', fontsize=12)
    ax.set_ylabel('Total Throughput (Mbps)', fontsize=12)
    plt.legend(title='Scheduling Algorithm')
    plt.tight_layout()
    plt.savefig(f"throughput_agg_{SCENARIO}.png", dpi=300)
    plt.show()

if __name__ == "__main__":
    data = load_data()
    if not data.empty: plot_thr(data)