library(fmsb)

# 1. Data Setup
radar_data <- data.frame(
  PDR = c(1, 0, 0.85, 0.60, 0.80, 0.75), 
  Fairness = c(1, 0, 1.00, 0.99, 1.00, 1.00),
  Efficiency = c(1, 0, 0.95, 0.70, 0.85, 0.80)
)
rownames(radar_data) <- c("Max", "Min", "G-RABA", "MAXCI", "PF", "RBAA")

# 2. Increase Export Size (Optional but recommended for high quality)
# png("multi_objective_synthesis.png", width = 1200, height = 1000, res = 150)

# 3. Plot with increased text and line sizes
radarchart(radar_data, 
           pcol = 1:4, 
           plwd = 4,                         # Increase line thickness
           title = "Multi-Objective Synthesis",
           cex.main = 2,                     # Increase Title size
           vlcex = 1.5,                      # Increase Variable Labels size (PDR, Fairness, etc.)
           cglcol = "grey", cglty = 1, axislcol = "grey", 
           caxislabels = seq(0, 1, 0.25), cglwd = 0.8
)

# 4. Increase Legend Size
legend("bottomright", 
       legend = rownames(radar_data)[3:6], 
       col = 1:4, 
       lty = 1, 
       lwd = 4,           # Match line thickness in legend
       bty = "n", 
       cex = 1.5          # Increase Legend text size
)

# dev.off() # Close the PNG device if used