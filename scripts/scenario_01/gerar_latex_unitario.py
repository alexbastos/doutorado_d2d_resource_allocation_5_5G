import os
import pandas as pd

# --- CONFIGURAÇÕES ---
CSV_BASE_DIR = "Simulations_Results"
PLOTS_BASE_DIR = "unit_trend_analysis_full"
ALGORITHMS = ['MAXCI', 'PF', 'RBAA', 'GRABA']
OUTPUT_TEX = "unit_results_report.tex"

def clean_latex(text):
    """Escapa rigorosamente caracteres que quebram o LaTeX."""
    return str(text).replace('_', r'\_').replace(':', r':').replace('%', r'\%')

latex_intro = r"""
\documentclass[a4paper,8pt]{report}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage[english]{babel}
\usepackage{graphicx}
\usepackage{booktabs}
\usepackage{float}
\usepackage{geometry}
\usepackage{longtable}
\usepackage{pdflscape}
\usepackage{subcaption}
\usepackage{amsmath}
\geometry{margin=1.5cm}

\title{Performance Report - Scenario 2 (HetNet) \\ \small stability analysis}
\author{PhD in Electrical Engineering}
\date{\today}

\begin{document}
\maketitle
\tableofcontents
\newpage
"""

def generate_report():
    # Definição dos blocos de métricas
    block1 = ['avgServerBlocks', 'cbrReceivedThroughput:mean', 'maxCqi', 'maxSINR', 'meanCqi', 'meanDelay']
    block2 = ['meanSINR', 'minCqi', 'minSINR', 'packetReceived:count']
    
    # Todas as métricas para a tabela
    all_metrics = ['meanSINR', 'minSINR', 'maxSINR', 'meanCqi', 'minCqi', 'maxCqi', 
                   'avgServerBlocks', 'cbrReceivedThroughput:mean', 'meanDelay', 'packetReceived:count']

    with open(OUTPUT_TEX, "w", encoding='utf-8') as f:
        f.write(latex_intro)

        for algo in ALGORITHMS:
            f.write(f"\\chapter{{Algorithm: {algo}}}\n")
            
            for exp_id in range(1, 73):
                folder_name = f"Scenario_2_Experiment_{exp_id}"
                plot_dir = os.path.join(PLOTS_BASE_DIR, algo, folder_name)
                csv_path = os.path.join(CSV_BASE_DIR, algo, folder_name, "data_experiments.csv")

                f.write(f"\\section{{{algo} - Experiment {exp_id}}}\n")

                if os.path.exists(plot_dir):
                    # Bloco 1 de Gráficos
                    f.write(r"\begin{figure}[H] \centering" + "\n")
                    for m in block1:
                        safe_m = m.replace(':', '_')
                        img_path = f"{PLOTS_BASE_DIR}/{algo}/{folder_name}/trend_{safe_m}.pdf"
                        f.write(r"  \begin{subfigure}{0.32\textwidth} \centering" + "\n")
                        f.write(f"    \\includegraphics[width=\\textwidth]{{{img_path}}}\n")
                        f.write(f"    \\caption{{{clean_latex(m)}}}\n")
                        f.write(r"  \end{subfigure} \hfill" + "\n")
                    f.write(r"\caption{Metric Trends (Part 1)} \end{figure}" + "\n")

                    # Bloco 2 de Gráficos
                    f.write(r"\begin{figure}[H] \centering" + "\n")
                    for m in block2:
                        safe_m = m.replace(':', '_')
                        img_path = f"{PLOTS_BASE_DIR}/{algo}/{folder_name}/trend_{safe_m}.pdf"
                        f.write(r"  \begin{subfigure}{0.32\textwidth} \centering" + "\n")
                        f.write(f"    \\includegraphics[width=\\textwidth]{{{img_path}}}\n")
                        f.write(f"    \\caption{{{clean_latex(m)}}}\n")
                        f.write(r"  \end{subfigure} \hfill" + "\n")
                    # USANDO RAW STRING PARA EVITAR ERRO DE CHAVES
                    f.write(r"\caption{Stability Analysis: " + f"{algo} - Exp {exp_id}" + r"} \end{figure}" + "\n")

                # Tabela
                if os.path.exists(csv_path):
                    try:
                        df = pd.read_csv(csv_path)
                        f.write(r"\begin{landscape}" + "\n")
                        f.write(r"\begin{table}[H]\centering\tiny" + "\n")
                        
                        col_setup = "c" * (len(all_metrics) + 1)
                        f.write(r"\begin{tabular}{" + col_setup + r"} \toprule" + "\n")
                        
                        header = [r"\textbf{Run}"] + [f"\\textbf{{{clean_latex(m)}}}" for m in all_metrics]
                        f.write(" & ".join(header) + r" \\ \midrule" + "\n")

                        for i, row in df.iterrows():
                            vals = [str(i+1)]
                            for m in all_metrics:
                                val = row[m] if m in df.columns else 0
                                vals.append(f"{val:.3f}")
                            f.write(" & ".join(vals) + r" \\" + "\n")
                        
                        # Linha de Média
                        mean_row = [r"\midrule \textbf{Mean}"]
                        for m in all_metrics:
                            val = df[m].mean() if m in df.columns else 0
                            mean_row.append(f"\\textbf{{{val:.3f}}}")
                        f.write(" & ".join(mean_row) + r" \\ \bottomrule" + "\n")
                        
                        f.write(r"\end{tabular}" + "\n")
                        f.write(r"\caption{Statistics for " + f"{algo} Exp {exp_id}" + r".} \end{table}" + "\n")
                        f.write(r"\end{landscape}" + "\n")
                    except Exception as e:
                        print(f"Erro no CSV {exp_id}: {e}")

                f.write(r"\newpage" + "\n")

        f.write(r"\end{document}")

if __name__ == "__main__":
    generate_report()
    print("PDF pronto para compilação.")