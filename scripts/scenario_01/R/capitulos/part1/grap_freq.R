library(ggplot2)

# Definindo o tamanho base (16 é ideal para documentos acadêmicos)
TAMANHO_FONTE <- 16

g <- ggplot(df_analise, aes(x = latency_ms, fill = algorithm)) +
  geom_histogram(bins = 15, alpha = 0.6, position = "identity") +
  facet_wrap(~algorithm) +
  labs(title = "Determinism Signature: Latency Frequency",
       subtitle = "Concentration of 72 experiments by latency range",
       x = "Latency (ms)", 
       y = "Frequency (Number of Experiments)") +
  theme_minimal(base_size = TAMANHO_FONTE) +
  theme(
    # Título em negrito e maior
    plot.title = element_text(face = "bold", size = TAMANHO_FONTE + 4),
    # Subtítulo levemente menor que o título
    plot.subtitle = element_text(size = TAMANHO_FONTE - 2),
    # Títulos dos eixos em negrito
    axis.title = element_text(face = "bold"),
    # Texto dos facets (os nomes dos algoritmos no topo) em negrito
    strip.text = element_text(face = "bold", size = TAMANHO_FONTE),
    # Remover legenda se os facets já identificam o algoritmo (opcional para limpar o gráfico)
    legend.position = "none" 
  )

print(g)

# ==========================================================
# SALVAMENTO AUTOMÁTICO (Fontes Embutidas via Ghostscript)
# ==========================================================
CAMINHO_DOWNLOADS <- "/Users/alex/Downloads"
scenario_label <- if (exists("cenario")) cenario$name else "Scenario"
DIR_SAIDA <- file.path(CAMINHO_DOWNLOADS, paste0("Graficos_Tese_Final_", scenario_label))
if (!dir.exists(DIR_SAIDA)) dir.create(DIR_SAIDA, recursive = TRUE)

# Carrega função helper se não existir
if (!exists("embed_fonts_gs")) source("utils_fontes.R")

pdf1 <- file.path(DIR_SAIDA, "determinism_signature_latency_frequency.pdf")
ggsave(pdf1, g, width = 10, height = 7)
embed_fonts_gs(pdf1)

cat("\n📊 Gráfico do script 'grap_freq.R' salvo em:", DIR_SAIDA, "\n")
