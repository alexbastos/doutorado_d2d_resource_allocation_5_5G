library(ggplot2)
library(dplyr)
library(tidyr)

# Definir um tamanho de fonte base para todos os gráficos
TAMANHO_FONTE <- 16

# ==========================================================
# 1. LATENCY DENSITY (Stability Signature)
# ==========================================================
g1 <- ggplot(df_analise, aes(x = latency_ms, fill = algorithm)) +
  geom_density(alpha = 0.4) +
  geom_vline(aes(xintercept = 20), linetype = "dashed", color = "black") + 
  labs(title = "Stability Signature: Latency Density",
       subtitle = "Evaluation of dispersion across 72 experiments",
       x = "Latency (ms)", y = "Probability Density",
       fill = "Algorithm") +
  theme_minimal(base_size = TAMANHO_FONTE) +
  theme(
    plot.title = element_text(face = "bold", size = TAMANHO_FONTE + 4),
    plot.subtitle = element_text(size = TAMANHO_FONTE - 2),
    axis.title = element_text(face = "bold")
  )

# ==========================================================
# 2. DISPERSION BOXPLOT (Seed Uniqueness)
# ==========================================================
g2 <- ggplot(df_analise, aes(x = algorithm, y = latency_ms, fill = algorithm)) +
  geom_boxplot(alpha = 0.5, outlier.shape = NA) +
  geom_jitter(width = 0.2, alpha = 0.4, size = 2) + # Aumentei o tamanho do ponto (size=2)
  labs(title = "Inter-experimental Variability",
       subtitle = "Individual dispersion of 72 seeds",
       x = "Algorithm", y = "Average Latency per Experiment (ms)") +
  theme_minimal(base_size = TAMANHO_FONTE) +
  theme(
    legend.position = "none",
    plot.title = element_text(face = "bold", size = TAMANHO_FONTE + 4),
    plot.subtitle = element_text(size = TAMANHO_FONTE - 2),
    axis.title = element_text(face = "bold")
  )

# ==========================================================
# 3. TEMPORAL BEHAVIOR (Snapshot Deep Dive)
# ==========================================================
df_temporal <- df_raw %>%
  filter(experiment_id == "Scenario_1_Experiment_1") %>%
  group_by(algorithm) %>%
  mutate(snapshot = row_number()) 

g3 <- ggplot(df_temporal, aes(x = snapshot, y = mean_delay, color = algorithm, group = algorithm)) +
  geom_line(linewidth = 1.2) + # Atualizado para linewidth (ggplot2 3.4.0+)
  geom_point(size = 3) +       # Pontos maiores para visibilidade
  labs(title = "Instantaneous Temporal Behavior (Experiment 1)",
       subtitle = "Delay evolution during simulation time",
       x = "Temporal Snapshots", y = "Instantaneous Latency (ms)",
       color = "Algorithm") +
  theme_minimal(base_size = TAMANHO_FONTE) +
  theme(
    plot.title = element_text(face = "bold", size = TAMANHO_FONTE + 2),
    plot.subtitle = element_text(size = TAMANHO_FONTE - 2),
    axis.title = element_text(face = "bold"),
    legend.title = element_text(face = "bold")
  )

# ==========================================================
# EXECUTION AND DISPLAY
# ==========================================================
print(g1)
print(g2)
print(g3)

# Opcional: Para salvar com alta qualidade e garantir que a fonte 
# não fique desproporcional ao tamanho do arquivo:
# ggsave("img/Rplot05.pdf", g1, width = 10, height = 7, units = "in")