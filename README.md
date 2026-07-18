# D2D Resource Allocation - 5G/5.5G Research Repository

This repository contains simulation data and specific post-processing R scripts used for generating plots and tables in the PhD thesis on resource allocation in Device-to-Device (D2D) networks.

---

## 📁 Repository Structure

Due to gitignore policies to keep the repository lightweight, only the simulation results and essential R plotting scripts are tracked.

### 1. `results/` (Raw Simulation Data)
This directory stores the complete simulation output data structured by scenario:
* **`scenario_01/`**: Consolidated results for Scenario 1.
  * `Simulations_Results/`: Subdirectories for each algorithm (`GRABA`, `MAXCI`, `PF`, `RBAA`) containing the `data_experiments.csv` files across the 72 experiments (`Scenario_1_Experiment_...`).
* **`scenario_02/`**: Consolidated results for Scenario 2.
  * `Simulations_Results/`: Similarly structured, containing metrics and log files for Scenario 2 simulations.

---

### 2. `scripts/` (Post-Processing & Plot Generation)
Only the following R scripts in `scenario_01` and `scenario_02` are tracked and versioned:

* **`scripts/scenario_01/R/` & `scripts/scenario_02/R/`**:
  * `00_carregamento.R`: Recursively loads CSV files, filters by scenario, and automatically renames `RBAH` to `RBAA`.
  * `00_carregamento_sem_GRABA.R`: A variant loader script that excludes the `G-RABA` algorithm.
  * `01_metricas.R`: Consolidates experiments and calculates Normalized PDR, Throughput, and Average Latency.
  * `gerar_graficos.R`: Plots PDR Boxplots (*Resilience Analysis*) and Average Latency Impact.
  * `grap_unicidade.R`: Generates latency density (*Stability Signature*), dispersion, and instantaneous behavior plots.
  * `capitulos/part1/grap_freq.R`: Frequency histogram for latency (*Determinism Signature*).

---

### 3. `algorithms/` (Simulation Core and Network Models)
This folder contains the network models and resource allocation algorithms designed for the OMNeT++ simulation framework. Subdirectories and files related to `GRABA` are excluded from the repository.
* **`RBAA/`**: Code base and implementation of the Robust Block Allocation Algorithm (RBAA).
* **`RBAA_omnet/`**: OMNeT++ modules and simulation setups using the standard RBAA.
* **`RBAA_omnet_customizado/`**: Customized version of the OMNeT++ RBAA implementation.
* **`GreedyNetwork.ned` & `GreedyResourceManager.ned`**: Network topology and resource manager declarations in NED language.
* **`omnetpp.ini`**: Simulation configuration file detailing parameters for running the experiments.

---


## 🚀 Running the Analysis in R

To execute the data processing and generate the plots, open your R/RStudio console and execute the following steps (using Scenario 1 as an example):

```R
# 1. Set the working directory (e.g., Scenario 1)
setwd("/Users/alex/Documents/projetos/doutorado_d2d_resource_allocation_5_5G/scripts/scenario_01/R")

# 2. Clear R workspace memory
rm(list = ls())

# 3. Load and process the simulation dataset
source("00_carregamento.R")
source("01_metricas.R")

# 4. Generate the desired plots (e.g., Latency Density)
source("grap_unicidade.R")
```
