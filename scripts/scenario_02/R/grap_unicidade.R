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
# Auto-detect scenario if not loaded in global environment
if (!exists("cenario")) {
  diretorio_atual <- getwd()
  cenario_name <- if (grepl("scenario_02", diretorio_atual, ignore.case = TRUE)) "Scenario_2" else "Scenario_1"
} else {
  cenario_name <- cenario$name
}

df_temporal <- df_raw %>%
  filter(experiment_id == paste0(cenario_name, "_Experiment_1")) %>%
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

# ==========================================================
# SALVAMENTO AUTOMÁTICO (Fontes Embutidas via Ghostscript)
# ==========================================================
CAMINHO_DOWNLOADS <- "/Users/alex/Downloads"
scenario_label <- if (exists("cenario")) cenario$name else "Scenario"
DIR_SAIDA <- file.path(CAMINHO_DOWNLOADS, paste0("Graficos_Tese_Final_", scenario_label))
if (!dir.exists(DIR_SAIDA)) dir.create(DIR_SAIDA, recursive = TRUE)

# Carrega função helper se não existir
if (!exists("embed_fonts_gs")) source("utils_fontes.R")

pdf1 <- file.path(DIR_SAIDA, "stability_signature_latency_density.pdf")
pdf2 <- file.path(DIR_SAIDA, "inter_experimental_variability_boxplot.pdf")
pdf3 <- file.path(DIR_SAIDA, "instantaneous_temporal_behavior_line.pdf")

ggsave(pdf1, g1, width = 10, height = 7)
ggsave(pdf2, g2, width = 10, height = 7)
ggsave(pdf3, g3, width = 10, height = 7)

embed_fonts_gs(pdf1)
embed_fonts_gs(pdf2)
embed_fonts_gs(pdf3)

cat("\n📊 Gráficos do script 'grap_unicidade.R' salvos em:", DIR_SAIDA, "\n")