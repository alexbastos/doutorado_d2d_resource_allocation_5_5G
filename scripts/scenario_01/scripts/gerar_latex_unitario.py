import os
import pandas as pd

# --- CONFIGURAÇÕES DE CAMINHOS ---
CSV_BASE_DIR = "Simulations_Results"
PLOTS_BASE_DIR = "unit_trend_analysis_full"
ALGORITHMS = ['MAXCI', 'PF', 'RBAH', 'GRABA']
OUTPUT_TEX = "unit_results_report.tex"

def clean_latex(text):
    """Escapa caracteres especiais do LaTeX para evitar erros de compilação."""
    return str(text).replace('_', r'\_').replace(':', r'\_').replace('%', r'\%').replace('#', r'\#').replace('$', r'\$')

# --- BLOCO 1: CABEÇALHO LATEX ---
# O pacote pdflscape garante que o PDF rotacione a página automaticamente no visualizador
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
\usepackage{array}
\usepackage{pdflscape}  % ESSENCIAL: Rotaciona a página no PDF
\usepackage{subcaption}
\geometry{margin=1cm}

\title{Comprehensive Performance Report - Simu5G \\ \small Multi-Metric Stability and Resource Analysis}
\author{PhD in Telecommunications Engineering}
\date{\today}

\begin{document}
\maketitle
\tableofcontents

\chapter{Simulation Scenarios}
\begin{longtable}{ccccc}
\caption{Detailed Simulation Parameters for Scenario 01.} \\
\toprule
\textbf{Exp. ID} & \textbf{D2D Pairs} & \textbf{Frequency} & \textbf{CBR (Bytes)} & \textbf{Speed} \\ \midrule
\endfirsthead
\toprule \textbf{Exp. ID} & \textbf{D2D Pairs} & \textbf{Frequency} & \textbf{CBR (Bytes)} & \textbf{Speed} \\ \midrule
\endhead
\bottomrule \endfoot
\lastfoot
"""

def get_scenario_rows():
    """Gera as 72 linhas do cenário 01 dinamicamente."""
    rows = ""
    pairs_list = [1, 10, 30, 50, 100, 200]
    idx = 1
    for p in pairs_list:
        for freq in ["700 MHz", "2 GHz"]:
            for cbr in [1000, 4000]:
                for speed in ["0 km/h", "3 km/h", "20 km/h"]:
                    rows += f"{idx} & {p} & {freq} & {cbr} & {speed} \\\\\n"
                    idx += 1
        rows += "\\midrule\n"
    return rows

# --- BLOCO 2: GERAÇÃO DO RELATÓRIO ---
def generate_full_report():
    with open(OUTPUT_TEX, 'w', encoding='utf-8') as f:
        # 1. Introdução e Tabela de Cenários
        f.write(latex_intro)
        f.write(get_scenario_rows())
        f.write(r"\end{longtable}" + "\n")
        
        # 2. Loop por Algoritmo
        for algo in ALGORITHMS:
            f.write(f"\\chapter{{Algorithm Performance: {algo}}}\n")
            
            # 3. Loop por Experimento (1 a 72)
            for exp_id in range(1, 73):
                f.write(f"\\section{{{algo} - Experiment {exp_id}}}\n")
                
                exp_plot_path = f"{PLOTS_BASE_DIR}/{algo}/Experiment_{exp_id}"
                
                # --- GRID DE GRÁFICOS (Incluindo avgServerBlocks e outros PDFs) ---
                if os.path.exists(exp_plot_path):
                    pdf_files = sorted([p for p in os.listdir(exp_plot_path) if p.endswith('.pdf')])
                    
                    if pdf_files:
                        # Inicia figura. Usamos H para forçar a posição.
                        f.write(r"\begin{figure}[H] \centering" + "\n")
                        
                        for count, pdf in enumerate(pdf_files):
                            # Quebra a cada 6 imagens para nova página/figura se necessário
                            if count > 0 and count % 6 == 0:
                                f.write(r"\caption{Metric Trends (Cont.)} \end{figure}" + "\n")
                                f.write(r"\begin{figure}[H] \centering" + "\n")
                            
                            full_path = os.path.join(exp_plot_path, pdf).replace('\\', '/')
                            
                            f.write(r"  \begin{subfigure}{0.32\textwidth} \centering" + "\n")
                            f.write(r"    \includegraphics[width=\textwidth]{" + full_path + r"}" + "\n")
                            
                            metric_name = clean_latex(pdf.replace('.pdf', '').replace('trend_', ''))
                            f.write(r"    \caption{" + metric_name + r"}" + "\n")
                            f.write(r"  \end{subfigure} \hfill" + "\n")
                            
                            # Adiciona quebra de linha visual no LaTeX a cada 3 imagens
                            if (count + 1) % 3 == 0:
                                f.write(r"\\ \vspace{0.3cm}" + "\n")
                        
                        f.write(r"\caption{Stability Analysis: " + algo + " - Experiment " + str(exp_id) + r"} \end{figure}" + "\n")

                # --- TABELA DE MÉTRICAS (Orientação Paisagem / Landscape) ---
                csv_folder = f"Scenario_1_Experiment_{exp_id}"
                csv_path = os.path.join(CSV_BASE_DIR, algo, csv_folder, "data_experiments.csv")
                
                if os.path.exists(csv_path):
                    df = pd.read_csv(csv_path)
                    cols = df.columns.tolist()
                    
                    # Abre o ambiente de rotação de página
                    f.write(r"\begin{landscape}" + "\n")
                    f.write(r"\begin{table}[H]\centering\tiny" + "\n")
                    
                    # Alinhamento: Run + Colunas do CSV
                    align = "c" * (len(cols) + 1)
                    f.write(f"\\begin{{tabular}}{{{align}}} \\toprule \n")
                    
                    header_cells = [r"\textbf{Run}"] + [f"\\textbf{{{clean_latex(c)}}}" for c in cols]
                    f.write(" & ".join(header_cells) + r" \\ \midrule" + "\n")
                    
                    # Preenchimento das 10 rodadas
                    for i, row in df.iterrows():
                        row_data = [str(i+1)] + [f"{val:.3f}" if isinstance(val, (float, int)) else str(val) for val in row]
                        f.write(" & ".join(row_data) + " \\\\ \n")
                    
                    # Linha de Resumo: Média (Mean)
                    f.write(r"\midrule \textbf{Mean}")
                    for col in cols:
                        if pd.api.types.is_numeric_dtype(df[col]):
                            f.write(f" & \\textbf{{{df[col].mean():.3f}}}")
                        else:
                            f.write(" & -")
                    
                    f.write(r" \\ \bottomrule \end{tabular}" + "\n")
                    f.write(r"\caption{Detailed statistics for " + algo + " - Experiment " + str(exp_id) + r".} \end{table}" + "\n")
                    f.write(r"\end{landscape}" + "\n") # Fecha ambiente de rotação
                
                f.write(r"\newpage" + "\n")

        f.write(r"\end{document}")

if __name__ == "__main__":
    try:
        generate_full_report()
        print(f"\n[SUCESSO] Arquivo LaTeX gerado: {OUTPUT_TEX}")
        print("Compilação recomendada: use o PDFLaTeX (ou XeLaTeX) no seu editor favorito.")
    except Exception as e:
        print(f"\n[ERRO] Falha ao gerar relatório: {e}")