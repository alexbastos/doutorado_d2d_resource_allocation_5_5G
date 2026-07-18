# === CONFIGURAÇÃO DE TRÁFEGO ===
# Valor total de pacotes enviados (Ptx) descoberto via engenharia reversa
TOTAL_SENT_FIXO <- 62415602 

df_analise <- df_raw %>%
  # Ajusta o nome do algoritmo de RBAA para RBAA, se houver
  mutate(algorithm = ifelse(algorithm == "RBAA", "RBAA", algorithm)) %>%
  # 1. AGRUPAMENTO
  # Agrupa por algoritmo e ID do experimento para consolidar as 10 linhas de cada CSV
  group_by(algorithm, experiment_id) %>%
  
  # 2. CONSOLIDAÇÃO
  summarise(
    # Para PDR: usamos o máximo acumulado (fim da simulação)
    packet_received_total = max(packet_received_count, na.rm = TRUE),
    
    # Para Latência e Throughput: média das observações do experimento
    latency_ms = mean(mean_delay, na.rm = TRUE),
    throughput_mean_mbps = mean(cbr_received_throughput_mean, na.rm = TRUE) / 1e6, 
    
    .groups = "drop"
  ) %>%
  
  # 3. CÁLCULO DO PDR NORMALIZADO
  mutate(
    pdr = (packet_received_total / TOTAL_SENT_FIXO) * 100
  )

# === RESULTADOS FINAIS PARA A TESE ===
cat("\n--- ESTATÍSTICAS DO CENÁRIO ---\n")
# Deve mostrar exatamente 72 para cada algoritmo
print(table(df_analise$algorithm))

cat("\n--- RESUMO DO PDR NORMALIZADO (0-100%) ---\n")
print(summary(df_analise$pdr))

# Salvar para uso externo (Opcional)
# write_csv(df_analise, "resultados_finais_cenario_1.csv")