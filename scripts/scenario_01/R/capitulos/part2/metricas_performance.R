library(ggplot2)
library(dplyr)

# =========================================================
# 1. CONFIGURAÇÃO DE CAMINHOS (SEM INTERAÇÃO)
# =========================================================
CAMINHO_DOWNLOADS <- "/Users/alex/Downloads"
# O script assume que df_analise já foi gerado pelos scripts 00 e 01
# Para automatizar o cenário, definimos a variável aqui:
SCENARIO <- "Scenario_2" 
DIR_FINAL <- file.path(CAMINHO_DOWNLOADS, paste0("Graficos_Tese_Final_", SCENARIO))

if (!dir.exists(DIR_FINAL)) dir.create(DIR_FINAL, recursive = TRUE)

# =========================================================
# 2. PREPARAÇÃO DOS DADOS
# =========================================================
df_plot <- df_analise %>%
  mutate(num_ue = as.numeric(gsub("[^0-9]", "", experiment_id))) %>%
  arrange(num_ue)

cores_tese <- c("GRABA" = "black", "MAXCI" = "red", "PF" = "blue", "RBAH" = "darkgreen")
shapes_tese <- c("GRABA" = 15, "MAXCI" = 16, "PF" = 17, "RBAH" = 18)

# =========================================================
# 3. FUNÇÃO DE PLOTAGEM (ESTILO IEEE)
# =========================================================
gerar_grafico_padrao <- function(df, y_var, y_label, title_label) {
  ggplot(df, aes(x = num_ue, y = .data[[y_var]], color = algorithm, shape = algorithm)) +
    geom_line(linewidth = 1) +
    geom_point(size = 4) +
    scale_color_manual(values = cores_tese) +
    scale_shape_manual(values = shapes_tese) +
    scale_x_continuous(breaks = seq(0, 200, by = 25)) +
    theme_bw() +
    theme(
      panel.grid.major = element_line(color = "grey90"),
      panel.grid.minor = element_blank(),
      axis.text = element_text(size = 12, color = "black"),
      axis.title = element_text(size = 14, face = "bold"),
      legend.position = "bottom",
      legend.title = element_blank(),
      plot.title = element_text(hjust = 0.5, size = 14, face = "bold")
    ) +
    labs(x = "Number of UEs", y = y_label, title = title_label)
}

# =========================================================
# 4. EXECUÇÃO AUTOMÁTICA E SALVAMENTO
# =========================================================
# O uso de 'message' e 'ggsave' não interrompe a execução
p1 <- gerar_grafico_padrao(df_plot, "pdr", "Packet Delivery Ratio (PDR %)", 
                           paste("Network Resilience: PDR (", SCENARIO, ")"))

p2 <- gerar_grafico_padrao(df_plot, "latency_ms", "Average E2E Delay (ms)", 
                           paste("Average Latency Impact (", SCENARIO, ")"))

p3 <- gerar_grafico_padrao(df_plot, "throughput_mean_mbps", "Aggregate Throughput (Mbps)", 
                           paste("System Capacity (", SCENARIO, ")"))

# Salvamento direto
ggsave(file.path(DIR_FINAL, "pdr_final.pdf"), p1, width = 8, height = 6)
ggsave(file.path(DIR_FINAL, "delay_final.pdf"), p2, width = 8, height = 6)
ggsave(file.path(DIR_FINAL, "throughput_final.pdf"), p3, width = 8, height = 6)

cat("\n✅ Execução concluída. Arquivos salvos em:", DIR_FINAL, "\n")