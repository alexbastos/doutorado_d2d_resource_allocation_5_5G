import matplotlib.pyplot as plt

# Dados baseados na sua tabela
experiments = ['Exp 1\n(Low Load)', 'Exp 70\n(High Load/Static)', 'Exp 72\n(High Load/20kmh)']
delays = [2.671, 2.659, 2.706]
pdr = [100.0, 99.9, 96.8]

fig, ax1 = plt.subplots(figsize=(10, 6))

# Configuração do Eixo Y1: Latência (Mean Delay)
color_delay = '#1f77b4'
ax1.set_xlabel('Scenario Complexity', fontweight='bold')
ax1.set_ylabel('Mean Delay (ms)', color=color_delay, fontweight='bold')
line1 = ax1.plot(experiments, delays, marker='o', color=color_delay, linewidth=3, label='Mean Delay (ms)')
ax1.tick_params(axis='y', labelcolor=color_delay)
ax1.set_ylim(0, 5) # Mantém escala consistente com os anteriores

# Configuração do Eixo Y2: PDR
ax2 = ax1.twinx()
color_pdr = '#d62728'
ax2.set_ylabel('PDR (%)', color=color_pdr, fontweight='bold')
line2 = ax2.plot(experiments, pdr, marker='s', linestyle='--', color=color_pdr, linewidth=2, label='PDR (%)')
ax2.tick_params(axis='y', labelcolor=color_pdr)
ax2.set_ylim(90, 101)

# Título e Estética
plt.title('G-RABA Resilience: From Low Density to High Mobility Stress', fontweight='bold', pad=15)
ax1.grid(True, alpha=0.3)

# Legenda unificada
lines = line1 + line2
labels = [l.get_label() for l in lines]
ax1.legend(lines, labels, loc='upper left', bbox_to_anchor=(0.7, 0.9))

plt.tight_layout()
plt.savefig('graba_resilience_v3.png', dpi=300)
plt.show()