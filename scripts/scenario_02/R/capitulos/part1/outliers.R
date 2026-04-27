df_analise %>%
  group_by(algorithm) %>%
  summarise(Pior_Caso_Latencia = max(latency_ms))