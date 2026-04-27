Projeto/
├── Simulations_Results/         # Dados brutos (já criados)
│   ├── [Algoritmo]/
│   │   └── Scenario_1_Experiment_[X]/
│   │       └── data_experiments.csv
├── scripts/                     # Onde ficarão os scripts de geração
│   ├── master_plotter.py        # Script mestre
│   └── [Algoritmo]/
│       └── scenario_experiment/ # Scripts unitários (opcional/automático)
└── results_plots/               # Onde os gráficos serão salvos para o LaTeX
    ├── unitary/                 # Gráficos por experimento
    ├── comparisons/             # Comparações entre algoritmos
    └── trends/                  # Métricas vs Experimentos