import os
import subprocess

# Adiciona o caminho do LaTeX ao PATH apenas para a execução deste script
latex_path = "/Library/TeX/texbin"
os.environ["PATH"] += os.pathsep + latex_path

# Agora chame o comando
subprocess.run(["latexmk", "-pdf", "-synctex=1", "unit_results_report.tex"])