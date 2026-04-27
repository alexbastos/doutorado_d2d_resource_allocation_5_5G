Script Python: Gerador de Gráficos de Comparação Multivariada. - script_01

Este script concatena os resultados dos 72 experimentos para criar três visões críticas:

Delay Evolution: Como o atraso cresce conforme aumentamos a densidade de UEs.

Resource Efficiency: A relação entre SINR e Throughput (quem aproveita melhor o canal ruim).

Spectral Fairness: A distribuição de blocos por usuário.





O que estes novos gráficos e textos entregam:

Visão Holística: Em vez de olhar para um experimento isolado, você mostra a tendência (o "Trendline"). Isso é o que orientadores e bancas de doutorado buscam.

Métricas do CSV: O gráfico de latência usa o meanDelay diretamente, e o de throughput usa o cbrReceivedThroughput:mean.

Argumentação 5.5G: O texto agora usa termos como "Delay-Shaping", "Capacity Collapse" e "Deterministic Bound", que são o estado da arte na literatura atual.

####################################


Script Python: Gerador de Gráficos de Performance 5.5G. -script_02

Este script processa os dados dos 72 experimentos, concatenando as métricas para gerar uma visão clara da evolução da rede.






Explicação Crítica dos Dados

A Queda do MAXCI: Os dados mostram que o MAXCI é "guloso". Ao focar no melhor SINR, ele deixa usuários com 20 km/h ou em borda de célula sem blocos, o que faz o PDR desabar.

O Equilíbrio do GRABA: O seu algoritmo "sacrifica" o throughput de pico de quem tem sinal excelente para garantir que quem tem um pacote de 4000B prestes a vencer receba os RBs necessários.

A Métrica de Ouro (Jitter): A escala logarítmica no gráfico de atraso é a prova de que o GRABA é determinístico, um requisito central do 5.5G.