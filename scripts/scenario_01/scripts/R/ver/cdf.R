# Gráfico de Probabilidade Acumulada
ggplot(df_raw_200ue, aes(x = latency_ms, color = algorithm)) +
  stat_ecdf(geom = "step", size = 1.2) +
  geom_vline(xintercept = 50, linetype = "dotted", color = "grey50") + # Limite URLLC
  annotate("text", x = 55, y = 0.2, label = "URLLC Target (50ms)", angle = 90) +
  labs(title = "CDF of Latency at Maximum Load (200 UEs)",
       x = "Latency (ms)", y = "Cumulative Probability") +
  theme_bw()