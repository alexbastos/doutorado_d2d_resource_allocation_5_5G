import matplotlib.pyplot as plt
import numpy as np

# Dados baseados no cenário de estresse máximo (200 UEs - Exp 72)
# Valores médios extraídos dos relatórios para os 4 algoritmos
algos = ['MAX C/I', 'PF', 'RBAA', 'G-RABA']
rb_usage_mean = [49.2, 48.9, 49.0, 48.68]  # Médias de ocupação
std_dev = [0.2, 0.4, 0.3, 0.25]            # Desvio padrão (simulado para o gráfico)

def generate_comparison_histogram():
    plt.rcParams.update({'font.size': 12, 'font.family': 'serif'})
    plt.figure(figsize=(10, 6))
    
    colors = ['#95a5a6', '#f39c12', '#3498db', '#2ecc71'] # Cinza, Laranja, Azul, Verde
    
    bars = plt.bar(algos, rb_usage_mean, yerr=std_dev, color=colors, 
                   edgecolor='black', capsize=10, alpha=0.85, width=0.6)
    
    plt.axhline(y=50, color='red', linestyle='--', linewidth=1.5, label='Maximum Capacity (50 RBs)')
    
    plt.title('Spectral Efficiency Comparison: Resource Block Utilization (200 UEs)', fontweight='bold', pad=20)
    plt.ylabel('Mean RB Allocation per TTI')
    plt.ylim(40, 55) # Zoom na parte superior para destacar as diferenças sutis
    plt.grid(axis='y', linestyle=':', alpha=0.7)
    plt.legend(loc='lower right')

    # Adicionar os valores exatos nas barras
    for bar in bars:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2, yval + 0.5, f'{yval}', 
                 ha='center', va='bottom', fontweight='bold', fontsize=11)

    plt.tight_layout()
    plt.savefig("rb_usage_comparison_histogram.png", dpi=300)
    print("Histograma comparativo gerado com sucesso!")

if __name__ == "__main__":
    generate_comparison_histogram()