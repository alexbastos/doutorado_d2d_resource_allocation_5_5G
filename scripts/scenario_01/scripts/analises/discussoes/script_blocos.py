import matplotlib.pyplot as plt
import numpy as np

# Dados extraídos fielmente do seu relatório Simu5G
scenarios = ['Exp 1\n(Baseline)', 'Exp 71\n(High Load/Mobility)', 'Exp 72\n(High Load/Mobility)']
rb_usage = [49.82, 48.67, 48.67]  # Resource Blocks (Max 50)
latency = [2.618, 2.659, 2.659]   # Mean Delay em ms
pdr = [100.0, 99.8, 96.8]        # Packet Delivery Ratio %

def generate_visuals():
    # Configuração de estilo acadêmico
    plt.rcParams.update({'font.size': 11, 'font.family': 'serif'})
    
    # --- Gráfico 1: Utilização de Resource Blocks (Barras) ---
    plt.figure(figsize=(8, 5))
    colors = ['#2ecc71', '#3498db', '#e74c3c'] # Verde, Azul, Vermelho
    bars = plt.bar(scenarios, rb_usage, color=colors, alpha=0.8, edgecolor='black', width=0.6)
    
    # Linha de capacidade máxima do sistema (50 RBs)
    plt.axhline(y=50, color='black', linestyle='--', linewidth=1, label='Max Carrier Capacity (50 RBs)')
    
    plt.title('G-RABA Spectral Efficiency: Resource Block Utilization', fontweight='bold', pad=15)
    plt.ylabel('Average Server Blocks (Units)')
    plt.ylim(0, 65) # Margem para os rótulos
    plt.legend(loc='upper right')
    
    # Adiciona os valores exatos acima de cada barra
    for bar in bars:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2, yval + 1, f'{yval}', ha='center', va='bottom', fontweight='bold')
    
    plt.grid(axis='y', linestyle=':', alpha=0.6)
    plt.tight_layout()
    plt.savefig("graba_rb_usage.png", dpi=300)
    plt.close() # Fecha para não sobrepor no próximo gráfico

    # --- Gráfico 2: Resiliência (Latência vs PDR) ---
    fig, ax1 = plt.subplots(figsize=(8, 5))
    
    ax1.set_xlabel('Scenario Complexity')
    ax1.set_ylabel('Mean Delay (ms)', color='blue', fontweight='bold')
    ax1.plot(scenarios, latency, 'bo-', linewidth=3, markersize=8, label='Latency')
    ax1.tick_params(axis='y', labelcolor='blue')
    ax1.set_ylim(0, 5)
    
    ax2 = ax1.twinx()
    ax2.set_ylabel('PDR (%)', color='red', fontweight='bold')
    ax2.plot(scenarios, pdr, 'rs--', linewidth=2, markersize=8, label='PDR')
    ax2.tick_params(axis='y', labelcolor='red')
    ax2.set_ylim(90, 105)
    
    plt.title('G-RABA Resilience: Stability under Load and Mobility', fontweight='bold', pad=15)
    ax1.grid(True, axis='both', linestyle='--', alpha=0.5)
    
    plt.tight_layout()
    plt.savefig("graba_resilience.png", dpi=300)
    
    print("Sucesso: Os gráficos 'graba_rb_usage.png' e 'graba_resilience.png' foram gerados.")

if __name__ == "__main__":
    generate_visuals()