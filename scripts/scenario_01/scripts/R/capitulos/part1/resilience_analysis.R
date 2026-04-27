library(dplyr)
library(ggplot2)

# 1. Critical Resilience Analysis (Worst Cases)
resilience_analysis <- df_analise %>%
  group_by(algorithm) %>%
  summarise(
    Mean_Latency = mean(latency_ms),
    Worst_Case_Max = max(latency_ms),
    Amplitude = max(latency_ms) - min(latency_ms)
  )

cat("\n--- CRITICAL RESILIENCE ANALYSIS (WORST CASES) ---\n")
print(resilience_analysis)

# 2. Throughput Efficiency Index
efficiency_index <- df_analise %>%
  mutate(efficiency = throughput_mean_mbps / latency_ms) %>%
  group_by(algorithm) %>%
  summarise(Mean_Efficiency = mean(efficiency)) %>%
  arrange(desc(Mean_Efficiency))

cat("\n--- RELATIVE EFFICIENCY INDEX ---\n")
print(efficiency_index)