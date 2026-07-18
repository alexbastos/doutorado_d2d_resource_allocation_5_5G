# D2D Resource Allocation - 5G/5.5G Research Repository

Este repositório contém os dados das simulações, códigos de pós-processamento (Python e R), além dos geradores de gráficos e tabelas para a tese de doutorado sobre alocação de recursos em redes Device-to-Device (D2D).

---

## 📁 Estrutura do Repositório

### 1. `results/` (Dados Brutos das Simulações)
Esta pasta armazena os resultados das simulações de rede, estruturados por cenário de simulação:
* **`scenario_01/`**: Resultados consolidados para o Cenário 1.
  * `Simulations_Results/`: Subpastas para cada algoritmo (`GRABA`, `MAXCI`, `PF`, `RBAA`) contendo os arquivos `data_experiments.csv` de cada um dos 72 experimentos (`Scenario_1_Experiment_...` e `Scenario_2_Experiment_...`).
* **`scenario_02/`**: Resultados consolidados para o Cenário 2.
  * `Simulations_Results/`: Organizado de forma similar ao Cenário 1, contendo os arquivos de log e métricas para as simulações do Cenário 2.

---

### 2. `scripts/` (Algoritmos e Pós-Processamento)
Centraliza os scripts em Python e R para análise de dados brutos e geração de gráficos de alta qualidade.

* **`scenario_01/` & `scenario_02/`**: Diretórios de desenvolvimento específicos para cada cenário.
  * **`R/`**: Scripts em R para análise estatística avançada e plotagem:
    * `00_carregamento.R`: Carrega os arquivos CSV recursivamente filtrando pelo cenário correspondente e renomeando `RBAH` para `RBAA` de forma automática.
    * `00_carregamento_sem_GRABA.R`: Versão do carregador que exclui o algoritmo G-RABA da base.
    * `01_metricas.R`: Consolida os experimentos e calcula o PDR Normalizado, Throughput e Latência Média.
    * `gerar_graficos.R`: Plota os gráficos de Boxplot de PDR (*Resilience Analysis*) e Impacto de Latência Média.
    * `grap_unicidade.R`: Gera os gráficos de densidade de latência (*Stability Signature*), dispersão e comportamento instantâneo.
    * `capitulos/`: Subpastas com scripts específicos divididos por capítulos (`part1` e `part2`):
      * `grap_freq.R`: Histograma de frequências de latência (*Determinism Signature*).
      * `robustez.R`: Curvas CDF de latência.
      * `trilema.R`: Gráficos de radar multi-objetivo.
      * `metricas_performance.R`: Gráficos de linhas (IEEE/Tese) salvos na pasta Downloads.
  * **Scripts Python (`.py`)**: Rotinas auxiliares para análise de tendências unitárias, agrupamentos e conversões secundárias para LaTeX.

* **`ILP/`**: Scripts relacionados à formulação de Programação Linear Inteira.
* **`complexidade/`**: Estudos de complexidade assintótica dos algoritmos (`RBAA` e baselines).

---

## 🚀 Como Executar as Análises no R

Para rodar qualquer análise, entre no console do RStudio e execute a sequência abaixo (o script detectará o cenário atual de forma automática baseando-se na pasta ativa):

```R
# 1. Definir o diretório de trabalho (exemplo para cenário 1)
setwd("/Users/alex/Documents/projetos/doutorado_d2d_resource_allocation_5_5G/scripts/scenario_01/R")

# 2. Limpar a memória do R
rm(list = ls())

# 3. Carregar e processar a base de dados
source("00_carregamento.R")
source("01_metricas.R")

# 4. Chamar o script do gráfico desejado (Exemplo: Densidade de Latência)
source("grap_unicidade.R")
```
