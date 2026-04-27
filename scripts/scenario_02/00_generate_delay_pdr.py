import pandas as pd
import matplotlib.pyplot as plt
import os

# --- PARÂMETROS DE CONFIGURAÇÃO ---
BASE_DIR = "Simulations_Results"
SCENARIO = "Scenario_2"
ALGO = "GRABA"
EXPS = [1, 71, 72]

# Configurações do OMNeT++ (Rigorosas)
SIM_TIME = 3600  # 1 hora real
INTERVAL = 0.01  # sendInterval = 10ms
PKTS_PER_UE = SIM_TIME / INTERVAL  # 360.000 pacotes por UE em 1h

def get_consolidated_metrics(exp_id):
    """Lê o CSV e calcula a média das 10 rodadas para o experimento."""
    path = os.path.join(BASE_DIR, ALGO, f"{SCENARIO}_Experiment_{exp_id}", "data_experiments.csv")
    
    if not os.path.exists(path):
        print(f" [!] Caminho não encontrado: {path}")
        return None
    
    try:
        df = pd.read_csv(path)
        
        # Mapeamento de carga (UEs)
        ue_map = {1: 1, 71: 150, 72: 200}
        num_ues = ue_map.get(exp_id, 10)
        
        # 1. Média das 10 rodadas para Delay
        avg_delay = df['meanDelay'].mean()
        
        # 2. Média das 10 rodadas para Pacotes Recebidos
        # Cada linha do CSV representa uma rodada. Pegamos a média delas.
        avg_received = df['packetReceived:count'].mean()
        
        # 3. Cálculo do PDR baseado na média (Rigoroso)
        total_sent_per_run = PKTS_PER_UE * num_ues
        pdr = (avg_received / total_sent_per_run) * 100
        pdr = min(pdr, 100.0) # Teto de 100%
        
        # Debug para conferência no terminal
        print(f"EXP {exp_id} ({num_ues} UEs):")
        print(f"  - Delay Médio (10 rodadas): {avg_delay:.4f} ms")
        print(f"  - Rec. Médio (10 rodadas): {avg_received:,.1f}")
        print(f"  - Sent Esperado: {total_sent_per_run:,.0f}")
        print(f"  - PDR Final: {pdr:.2f}%")
        print("-" * 30)
        
        return {'delay': avg_delay, 'pdr': pdr, 'ues': num_ues}
        
    except Exception as e:
        print(f" [ERRO] Falha ao processar Exp {exp_id}: {e}")
        return None

def plot_resilience():
    delays, pdrs, x_labels = [], [], []
    
    for eid in EXPS:
        m = get_consolidated_metrics(eid)
        if m:
            delays.append(m['delay'])
            pdrs.append(m['pdr'])
            x_labels.append(f"Exp {eid}\n({m['ues']} UE)")

    if not delays:
        print("Nenhum dado encontrado para gerar o gráfico.")
        return

    # Criar figura com dois eixos Y
    fig, ax1 = plt.subplots(figsize=(10, 6), dpi=300)

    # Configuração do Eixo Delay (Esquerda)
    ax1.set_xlabel('Cenários de Carga (Número de UEs)', fontweight='bold')
    ax1.set_ylabel('Atraso Médio (ms)', color='#2980b9', fontweight='bold')
    ax1.plot(x_labels, delays, color='#2980b9', marker='o', linewidth=3, markersize=12, label='Delay')
    ax1.tick_params(axis='y', labelcolor='#2980b9')
    ax1.grid(True, linestyle='--', alpha=0.6)

    # Configuração do Eixo PDR (Direita)
    ax2 = ax1.twinx()
    ax2.set_ylabel('Taxa de Entrega de Pacotes - PDR (%)', color='#c0392b', fontweight='bold')
    ax2.plot(x_labels, pdrs, color='#c0392b', marker='s', linestyle='--', linewidth=3, markersize=12, label='PDR')
    ax2.tick_params(axis='y', labelcolor='#c0392b')
    
    # Escala do PDR: Começa em 0 para mostrar a queda real, ou 90 se quiser dar zoom
    ax2.set_ylim(0, 105) 

    plt.title(f'Análise de Resiliência: Algoritmo {ALGO} (Média de 10 Rodadas)', fontweight='bold', fontsize=14)
    
    # Legendas combinadas
    lines, labels = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax2.legend(lines + lines2, labels + labels2, loc='center right')

    plt.tight_layout()
    plt.savefig(f"resiliencia_{ALGO.lower()}_media_10rodadas.png")
    print(f"\n [SUCESSO] Gráfico salvo como: resiliencia_{ALGO.lower()}_media_10rodadas.png")

if __name__ == "__main__":
    plot_resilience()