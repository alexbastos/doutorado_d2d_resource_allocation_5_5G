df_analise %>%
  mutate(eficiencia = throughput_mean_mbps / latency_ms) %>%
  group_by(algorithm) %>%
  summarise(Eficiencia_Media = mean(eficiencia))