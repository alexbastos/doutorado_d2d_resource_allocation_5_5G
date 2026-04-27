library(agricolae)

# ==========================================================
# SCRIPT 3: ANÁLISE ESTATÍSTICA (FOCO EM LATÊNCIA)
# ==========================================================

# 1. Executar ANOVA para a métrica de Latência
# Utilizamos latency_ms pois o PDR foi estatisticamente igual neste cenário
modelo_anova_lat <- aov(latency_ms ~ algorithm, data = df_analise)

cat("\n--- RESULTADO ANOVA (LATÊNCIA) ---\n")
print(summary(modelo_anova_lat))

# 2. Teste de Tukey para verificar a superioridade do GRABA
# O p-value (Pr(>F)) deve ser < 0.05 para procedermos
p_val <- summary(modelo_anova_lat)[[1]][["Pr(>F)"]][1]

if (p_val < 0.05) {
  cat("\n--- DIFERENÇAS SIGNIFICATIVAS ENCONTRADAS (TUKEY) ---\n")
  
  # O teste HSD.test gera os grupos de letras (a, b, c...)
  res_tukey_lat <- HSD.test(modelo_anova_lat, "algorithm", group = TRUE)
  
  # Mostra as médias e as letras de significância
  print(res_tukey_lat$groups)
  
  cat("\nInterpretação: Algoritmos com letras diferentes são significativamente distintos.\n")
} else {
  cat("\nNão houve diferença estatística na latência (p =", round(p_val, 3), ").\n")
}

# 3. Verificação de Normalidade (Opcional, para validar a ANOVA)
# cat("\n--- TESTE DE NORMALIDADE (SHAPIRO-WILK) ---\n")
# print(shapiro.test(residuals(modelo_anova_lat)))