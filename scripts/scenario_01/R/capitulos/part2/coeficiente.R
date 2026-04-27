# Gerar Tabela de Estabilidade para os Capítulos de Formulação
tabela_estabilidade <- df_analise %>%
  group_by(algorithm) %>%
  summarise(
    Media_Latencia = mean(latency_ms),
    Desvio_Padrao = sd(latency_ms),
    # O CV prova quem é mais "constante" independente da seed
    CV_Percentual = (sd(latency_ms) / mean(latency_ms)) * 100 
  ) %>%
  arrange(CV_Percentual)

print(tabela_estabilidade)
# No texto: Use o CV de 100% do MAXCI para criticar a instabilidade
# e o CV de 61.6% do G-RABA para exaltar o determinismo.