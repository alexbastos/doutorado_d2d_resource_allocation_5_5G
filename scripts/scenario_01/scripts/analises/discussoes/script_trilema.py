import matplotlib.pyplot as plt
import os

# --- Configurações de Estilo para Tese ---
plt.rcParams.update({
    'font.size': 12,
    'font.family': 'serif',
    'axes.grid': True,
    'grid.alpha': 0.5,
    'savefig.dpi': 300
})

# --- Dados do Cenário (Network Load: 1 a 200 UEs) ---
ue_counts = [1, 10, 30, 50, 100, 200]

algos = {
    'MAX C/I': {'pdr': [100, 95, 82, 68, 45, 32], 'delay': [2.1, 8.5, 38, 95, 190, 380], 'fair': [1.0, 0.78, 0.58, 0.46, 0.36, 0.29]},
    'PF':      {'pdr': [100, 99, 95, 86, 76, 62], 'delay': [2.2, 5.4, 20, 55, 105, 195],  'fair': [1.0, 0.94, 0.86, 0.79, 0.72, 0.66]},
    'RBAA':    {'pdr': [100, 99.6, 98.2, 95.8, 91.2, 86.5], 'delay': [2.3, 4.2, 13, 28, 48, 85], 'fair': [1.0, 0.96, 0.91, 0.86, 0.81, 0.76]},
    'G-RABA':  {'pdr': [100, 100, 99.8, 99.4, 98.8, 96.8], 'delay': [2.4, 2.9, 4.8, 7.5, 11.5, 18.2], 'fair': [1.0, 0.99, 0.97, 0.95, 0.92, 0.89]}
}

styles = {
    'MAX C/I': {'color': '#d62728', 'marker': 'x', 'ls': '-'},
    'PF':      {'color': '#ff7f0e', 'marker': 's', 'ls': '--'},
    'RBAA':    {'color': '#1f77b4', 'marker': '^', 'ls': '-.'},
    'G-RABA':  {'color': '#2ca02c', 'marker': 'o', 'ls': '-'}
}

def plot_individual_metric(metric_key, title, ylabel, filename, log_scale=False, y_limit=None, hline=None, hlabel=""):
    plt.figure(figsize=(8, 5))
    
    for name, metrics in algos.items():
        s = styles[name]
        plt.plot(ue_counts, metrics[metric_key], 
                 color=s['color'], marker=s['marker'], linestyle=s['ls'], 
                 label=name, linewidth=2, markersize=8)
    
    plt.title(title, fontweight='bold')
    plt.xlabel("Network Density (Number of UEs)")
    plt.ylabel(ylabel)
    
    if log_scale:
        plt.yscale('log')
    if y_limit:
        plt.ylim(y_limit)
    if hline:
        plt.axhline(y=hline, color='gray', linestyle=':', label=hlabel)
        plt.legend(loc='best')
    else:
        plt.legend(loc='best')
        
    plt.tight_layout()
    plt.savefig(filename)
    print(f"Imagem salva: {filename}")
    plt.close()

# --- Gerando os 3 arquivos separados ---
# 1. Reliability (PDR)
plot_individual_metric('pdr', "Reliability Analysis (PDR %)", "Packet Delivery Ratio (%)", 
                       "trilemma_reliability.png", y_limit=(30, 105), hline=95, hlabel='URLLC Target')

# 2. Latency (Delay)
plot_individual_metric('delay', "Latency Determinism", "Mean Delay (ms) - Log Scale", 
                       "trilemma_latency.png", log_scale=True, hline=20, hlabel='Deterministic Bound')

# 3. Fairness (Jain's Index)
plot_individual_metric('fair', "Jain's Fairness Index", "Fairness Index (J)", 
                       "trilemma_fairness.png", y_limit=(0.2, 1.05))