# Filtrar apenas o Experimento 1 (ou qualquer um que represente bem o cenário)
# Este script gera o gráfico de linhas horizontais que discutimos
df_micro <- df_raw %>%
  filter(experiment_id == "Scenario_1_Experiment_1") %>% # Foco na unicidade
  group_by(algorithm) %>%
  mutate(snapshot = row_number())

ggplot(df_micro, aes(x = snapshot, y = mean_delay, color = algorithm, group = algorithm)) +
  geom_line(size = 1.2) +
  geom_point(size = 2) +
  labs(title = "Comportamento Temporal Instantâneo - Experimento 1",
       subtitle = "Análise de estabilidade snapshot-a-snapshot",
       x = "Tempo da Simulação (Snapshots)", y = "Latência Instantânea (ms)") +
  theme_minimal()
# No texto: Use este gráfico para mostrar que o RBAH é estável.