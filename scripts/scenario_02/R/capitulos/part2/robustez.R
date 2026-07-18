library(ggplot2)

# =========================================================
# AJUSTE DE COLUNA: 
# Se usar df_raw, a coluna é 'mean_delay'. 
# Se usar df_analise, a coluna é 'latency_ms'.
# =========================================================

# Recomendação: usar df_raw para a CDF ter mais pontos e ser mais precisa
ggplot(df_raw, aes(x = mean_delay, color = algorithm)) +
  stat_ecdf(geom = "step", linewidth = 1.2) + # Atualizado de 'size' para 'linewidth'
  scale_x_continuous(limits = c(0, 150)) + 
  scale_color_manual(values = c("GRABA" = "black", "MAXCI" = "red", "PF" = "blue", "RBAA" = "darkgreen")) +
  labs(title = "Análise de Confiabilidade: CDF de Latência",
       subtitle = "Cenário 2 - Saturação com 200 UEs",
       x = "Latência (ms)", 
       y = "Probabilidade Acumulada P(X <= x)",
       color = "Algoritmo") +
  geom_hline(yintercept = 0.95, linetype = "dashed", color = "grey50") + 
  theme_bw() +
  theme(legend.position = "bottom")

# Salvar automaticamente em Downloads como os outros
DIR_SAIDA <- "/Users/alex/Downloads"
# Carrega função helper se não existir
if (!exists("embed_fonts_gs")) source("utils_fontes.R")

pdf_file <- file.path(DIR_SAIDA, "cdf_latencia_robustez.pdf")
ggsave(pdf_file, width = 8, height = 6)
embed_fonts_gs(pdf_file)