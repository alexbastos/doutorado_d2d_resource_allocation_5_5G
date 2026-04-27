# Script para Radar Chart (Utilizar biblioteca fmsb)
library(fmsb)

# Criar dataframe com os valores normalizados (0 a 1)
# O G-RABA deve aparecer como a 'fronteira externa' do gráfico
radarchart(df_trilemma_norm, 
           pcol = c("blue", "red", "green", "purple"), # Cores para cada algoritmo
           plwd = 3, title = "O Trilemma Capacity-Fairness-Latency (200 UEs)")