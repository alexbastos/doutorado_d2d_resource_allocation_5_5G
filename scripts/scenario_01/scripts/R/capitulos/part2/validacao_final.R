library(agricolae)

# 1. ANOVA da Latência (O ponto forte do G-RABA)
modelo_lat <- aov(latency_ms ~ algorithm, data = df_analise)

# 2. Teste de Tukey (Gera os grupos 'a' e 'b')
res_tukey <- HSD.test(modelo_lat, "algorithm", group = TRUE)

# 3. Gráfico de Médias com Intervalo de Confiança
ggplot(df_analise, aes(x = algorithm, y = latency_ms, color = algorithm)) +
  stat_summary(fun = mean, geom = "point", size = 4) +
  stat_summary(fun = mean, geom = "errorbar", width = 0.2) +
  labs(title = "Impacto da Latência Média: G-RABA vs Baselines",
       y = "Mean Delay (ms)", x = "Algoritmo") +
  theme_light()
# No texto: Use este para mostrar o G-RABA liderando o grupo de baixa latência.