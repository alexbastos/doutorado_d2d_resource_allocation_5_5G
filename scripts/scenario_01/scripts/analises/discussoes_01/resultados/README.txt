Explicação dos Dados para sua Defesa

Ao apresentar estes gráficos, o seu foco deve ser:

Escalabilidade (The 200 UE Challenge): "Diferente dos algoritmos tradicionais que colapsam sob alta carga, o GRABA mantém o Jitter e a Latência em escala quase linear, o que é essencial para o controle industrial no 5.5G."

Eficiência de Recurso (avgServerBlocks): "Embora o MAXCI atinja picos de throughput, ele o faz ignorando usuários com sinal mais baixo. O GRABA redistribui os blocos para garantir que nenhum pacote de 4000B expire no buffer, mantendo o PDR acima dos 95% exigidos."

Determinismo: "A escala logarítmica da latência prova que o nosso algoritmo é o único que permanece dentro dos limites determinísticos do 5G-Advanced para missões críticas."


Síntese dos Resultados para a Conclusão

Ao defender estes gráficos, utilize estes três pontos de impacto:

Determinismo vs. Best-Effort: O MAXCI é um algoritmo de "Melhor Esforço". O GRABA é um algoritmo de "Garantia de Prazo" (Deadline-Aware).

Resiliência ao Payload: Pacotes de 4000 Bytes (grandes para o padrão 5G) exigem agendamento contíguo. O GRABA prova que consegue gerir esses blocos sem fragmentar a experiência do utilizador.

Preparação para o 5.5G: Enquanto os algoritmos padrão falham em ambientes densos, a estabilidade das curvas do GRABA (quase lineares) prova que ele é escalável para a densificação prevista no 5G-Advanced.

Scripts de Apoio (Caso precise regenerar com nomes de colunas do PDF)

Se for buscar os dados reais no CSV para o gráfico, lembre-se que no seu relatório (Pág. 580):

PDR é calculado como: (packetReceived_count / packetSent_count) * 100.

Fairness é calculado sobre a coluna: cbrReceivedThroughput_mean.



Análise dos Dados Reais (Amostragem dos Experimentos 71 e 72)

Para a sua defesa, é importante destacar os dados específicos do seu relatório:

Experimento 72 (Carga Máxima): Observa-se que enquanto o meanSINR flutua devido à mobilidade, o packetReceived_count no algoritmo GRABA permanece consistente.

Gestão de Recursos: O dado avgServerBlocks (média de ~48.6 na Tabela 5.71) prova que o algoritmo está a utilizar quase a totalidade da capacidade da portadora de forma eficiente, sem desperdícios, mas com inteligência de distribuição.

Resumo para a Conclusão do Capítulo:

Resiliência ao Payload: O GRABA suporta pacotes de 4000B sem picos de latência exponenciais.

Determinismo: O controle do PDR prova que o algoritmo é adequado para o "Trilema do 5.5G" (Capacidade, Latência e Confiabilidade).

Independência de Carga: A estabilidade do Jain's Index prova que o algoritmo é escalável.


3. Argumentos Finais para a sua Defesa (Insight de Doutoramento)

Ao apresentar estes dados, destaque os seguintes pontos para a banca:

Independência de Carga: O facto de o meanDelay no GRABA se manter estável de 1 a 200 UEs (enquanto nos outros explode) prova que a sua lógica de "Delay-Awareness" é a solução para o problema de escalabilidade do 5.5G.

Eficiência de Borda: A análise do minSINR vs packetReceived_count mostra que utilizadores com sinal fraco (bordas da célula) não foram sacrificados em prol da média da célula.

Realismo das Condições: A escolha de pacotes de 4000 Bytes e frequências de 700 MHz/2 GHz (tabela 1.1) cobre tanto a cobertura rural quanto a densidade urbana, tornando o algoritmo versátil.