library(ggplot2)

# Definindo o tamanho base (16 é ideal para documentos acadêmicos)
TAMANHO_FONTE <- 16

ggplot(df_analise, aes(x = latency_ms, fill = algorithm)) +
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
