import matplotlib.pyplot as plt

# Dados consolidados do relatório (G-RABA)
scenarios = ['Exp 1\n(Low Load)', 'Exp 70\n(High Load/Static)', 'Exp 72\n(High Load/20kmh)']
latency = [2.62, 2.659, 2.659]  # Valores estáveis do relatório
pdr = [100.0, 99.8, 96.8]       # PDR aproximado extraído das contagens de pacotes

def plot_thesis_comparison():
    plt.rcParams.update({'font.size': 12, 'font.family': 'serif'})
    fig, ax1 = plt.subplots(figsize=(10, 6))

    # Eixo da Latência
    color = 'tab:blue'
    ax1.set_xlabel('Scenario Complexity')
    ax1.set_ylabel('Mean Delay (ms)', color=color)
    ax1.plot(scenarios, latency, color=color, marker='o', linewidth=3, label='Latency')
    ax1.tick_params(axis='y', labelcolor=color)
    ax1.set_ylim(0, 5)

    # Eixo do PDR (Gêmeo)
    ax2 = ax1.twinx()
    color = 'tab:red'
    ax2.set_ylabel('PDR (%)', color=color)
    ax2.plot(scenarios, pdr, color=color, marker='s', linestyle='--', linewidth=2, label='PDR')
    ax2.tick_params(axis='y', labelcolor=color)
    ax2.set_ylim(90, 101)

    plt.title('G-RABA Resilience: From Low Density to High Mobility Stress', fontweight='bold')
    ax1.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig("graba_resilience_evolution.png", dpi=300)
    plt.show()

if __name__ == "__main__":
    plot_thesis_comparison()