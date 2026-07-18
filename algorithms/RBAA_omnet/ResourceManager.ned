package seu_projeto_omnet; // Substitua pelo nome do seu pacote

simple ResourceManager
{
    parameters:
        string initialResourceBlocks = default("25"); // Ex: "25,26,27"
        string ch_s_ids_str = default("1,2,3");     // Ex: "1,2,3"
        string ch_d_ids_str = default("3,4,5");     // Ex: "3,4,5"
        // A lista de adjacências pode ser complexa de passar como parâmetro.
        // Para este exemplo, usamos uma configuração fixa no código C++.
        @display("i=block/cogwheel");
    gates:
        // input triggerIn; // Opcional: se acionado por mensagem externa
        // output allocationOut; // Opcional: para enviar resultados da alocação
}