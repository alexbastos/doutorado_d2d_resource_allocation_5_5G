library(tidyverse)
library(janitor)

# === CONFIGURAÇÃO DE CAMINHO ===
CAMINHO_BASE <- "/Users/alex/Documents/doutorado/nar/scripts_gerar_resultados/color/ieee_access/Simulations_Results" 

carregar_experimentos_cenario_unico <- function(caminho_base) {
  
  if (!dir.exists(caminho_base)) stop("ERRO: Pasta raiz não encontrada!")
  
  # Lista as pastas dos algoritmos e FILTRA para remover o GRABA
  algoritmos <- list.dirs(caminho_base, full.names = FALSE, recursive = FALSE) %>%
    as_tibble() %>%
    filter(!grepl("GRABA", value, ignore.case = TRUE)) %>% # Remove o diretório do G-RABA
    pull(value)
  
  df_lista <- list()
  
  for (alg in algoritmos) {
    caminho_alg <- file.path(caminho_base, alg)
    
    # Busca recursiva por CSVs
    arquivos <- list.files(caminho_alg, pattern = "\\.csv$", full.names = TRUE, recursive = TRUE)
    
    # FILTRO DE SEGURANÇA: Mantém apenas arquivos do cenário desejado
    arquivos <- arquivos[grepl("Scenario_1", arquivos)]
    
    if (length(arquivos) > 0) {
      message(paste("==> Carregando", length(arquivos), "experimentos para:", alg))
      
      temp_df <- arquivos %>%
        map_df(function(arq) {
          read_csv(arq, show_col_types = FALSE) %>% 
            clean_names() %>%
            mutate(
              algorithm = alg,
              # Captura o nome da pasta (ex: Experiment_1) para garantir a unicidade
              experiment_id = basename(dirname(arq))
            )
        })
      df_lista[[alg]] <- temp_df
    }
  }
  
  # Consolida tudo em um único dataframe
  df_final <- bind_rows(df_lista)
  return(df_final)
}

# Execução
df_raw <- carregar_experimentos_cenario_unico(CAMINHO_BASE)

# Verificação: o GRABA não deve aparecer aqui
message("\nAlgoritmos carregados:")
print(unique(df_raw$algorithm))