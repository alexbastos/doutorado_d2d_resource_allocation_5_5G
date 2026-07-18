library(ggplot2)

# Definindo um tamanho base (16 é excelente para leitura em teses/artigos)
TAMANHO_FONTE <- 16

# 1. Resilience Analysis: PDR Boxplot
g1 <- ggplot(df_analise, aes(x = algorithm, y = pdr, fill = algorithm)) +
  geom_boxplot(alpha = 0.7) +
  geom_jitter(width = 0.2, alpha = 0.3) + 
  labs(title = "Resilience Analysis: PDR by Algorithm",
       subtitle = "Single Scenario - 72 Experiments per Algorithm",
       y = "Packet Delivery Ratio (%)", 
       x = "Algorithm") +
  theme_minimal(base_size = TAMANHO_FONTE) +
  theme(
    legend.position = "none",
    # Título em negrito e maior que o texto base
    plot.title = element_text(face = "bold", size = TAMANHO_FONTE + 4),
    # Subtítulo um pouco menor
    plot.subtitle = element_text(size = TAMANHO_FONTE - 2),
    # Títulos dos eixos em negrito para destaque
    axis.title = element_text(face = "bold"),
    # Aumentando os números dos eixos
    axis.text = element_text(size = TAMANHO_FONTE)
  )

print(g1)

# 2. Average Latency Impact
g2 <- ggplot(df_analise, aes(x = algorithm, y = latency_ms, color = algorithm)) +
  stat_summary(fun = mean, geom = "point", size = 5) + # Aumentado o ponto para visibilidade
  stat_summary(fun = mean, geom = "errorbar", width = 0.2, linewidth = 1.2) + # Linha mais grossa
  labs(title = "Average Latency Impact",
       subtitle = "Mean and Confidence Interval",
       y = "Mean Delay (ms)",
       x = "Algorithm") +
  theme_light(base_size = TAMANHO_FONTE) +
  theme(
    legend.position = "none",
    plot.title = element_text(face = "bold", size = TAMANHO_FONTE + 4),
    plot.subtitle = element_text(size = TAMANHO_FONTE - 2),
    axis.title = element_text(face = "bold"),
    axis.text = element_text(size = TAMANHO_FONTE)
  )

print(g2)

# ==========================================================
# SALVAMENTO AUTOMÁTICO (Fontes Embutidas via Ghostscript)
# ==========================================================
CAMINHO_DOWNLOADS <- "/Users/alex/Downloads"
scenario_label <- if (exists("cenario")) cenario$name else "Scenario"
DIR_SAIDA <- file.path(CAMINHO_DOWNLOADS, paste0("Graficos_Tese_Final_", scenario_label))
if (!dir.exists(DIR_SAIDA)) dir.create(DIR_SAIDA, recursive = TRUE)

# Carrega função helper se não existir
if (!exists("embed_fonts_gs")) source("utils_fontes.R")

pdf1 <- file.path(DIR_SAIDA, "resilience_analysis_pdr_boxplot.pdf")
pdf2 <- file.path(DIR_SAIDA, "average_latency_impact_errorbar.pdf")

ggsave(pdf1, g1, width = 10, height = 6)
ggsave(pdf2, g2, width = 10, height = 6)

embed_fonts_gs(pdf1)
embed_fonts_gs(pdf2)

cat("\n📊 Gráficos do script 'gerar_graficos.R' salvos em:", DIR_SAIDA, "\n")
