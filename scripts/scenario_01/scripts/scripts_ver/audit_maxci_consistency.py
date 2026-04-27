import os
import pandas as pd

# Configurações
BASE_DIR = "Simulations_Results/MAXCI"
TOTAL_EXPERIMENTS = 72

def audit_maxci_data():
    print(f"{'='*60}")
    print(f"AUDITORIA DE CONSISTÊNCIA: DIRETÓRIO MAXCI")
    print(f"Critério: Scenario 1 deve ter avgServerBlocks <= 1.0 (1 UE)")
    print(f"{'='*60}\n")

    errors_found = 0
    
    for exp_id in range(1, TOTAL_EXPERIMENTS + 1):
        folder_name = f"Scenario_1_Experiment_{exp_id}"
        file_path = os.path.join(BASE_DIR, folder_name, "data_experiments.csv")
        
        if not os.path.exists(file_path):
            print(f"⚠️  [EXP {exp_id}]: Arquivo não encontrado.")
            continue
            
        try:
            df = pd.read_csv(file_path)
            
            # Verificação 1: Existe a coluna avgServerBlocks?
            if 'avgServerBlocks' not in df.columns:
                print(f"❌ [EXP {exp_id}]: Coluna 'avgServerBlocks' ausente!")
                errors_found += 1
                continue

            # Verificação 2: Algum valor excede 1.0 no cenário unitário?
            invalid_rows = df[df['avgServerBlocks'] > 1.0]
            
            if not invalid_rows.empty:
                max_val = df['avgServerBlocks'].max()
                print(f"❌ [EXP {exp_id}]: INCONSISTENTE! Encontrado valor {max_val}. (Deveria ser <= 1.0)")
                errors_found += 1
            else:
                # Opcional: print(f"✅ [EXP {exp_id}]: OK.")
                pass

        except Exception as e:
            print(f"🔥 [EXP {exp_id}]: Erro ao ler CSV: {e}")

    print(f"\n{'='*60}")
    if errors_found == 0:
        print("🚀 RESULTADO: Todos os arquivos estão consistentes com 1 UE!")
    else:
        print(f"❗ RESULTADO: Encontradas {errors_found} inconsistências.")
    print(f"{'='*60}")

if __name__ == "__main__":
    audit_maxci_data()