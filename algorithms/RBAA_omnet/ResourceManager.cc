#include "ResourceManager.h" // Certifique-se que o nome do header está correto
#include <sstream>     // Para std::stringstream no parsing

Define_Module(ResourceManager);

// Converte uma string como "1,2,3" para um std::vector<int>
void ResourceManager::parseIntegerList(const std::string& s, std::vector<int>& vec) {
    vec.clear();
    if (s.empty()) return;
    std::stringstream ss(s);
    std::string item;
    while (std::getline(ss, item, ',')) {
        try {
            vec.push_back(std::stoi(item));
        } catch (const std::invalid_argument& ia) {
            EV_ERROR << "Inteiro inválido na lista: " << item.c_str() << " da string: " << s.c_str() << endl;
        } catch (const std::out_of_range& oor) {
            EV_ERROR << "Inteiro fora do intervalo na lista: " << item.c_str() << " da string: " << s.c_str() << endl;
        }
    }
}

// Converte uma string como "25,26,27" para um std::set<int>
void ResourceManager::parseIntegerSet(const std::string& s, std::set<int>& set_val) {
    set_val.clear();
    if (s.empty()) return;
    std::stringstream ss(s);
    std::string item;
    while (std::getline(ss, item, ',')) {
         try {
            set_val.insert(std::stoi(item));
        } catch (const std::invalid_argument& ia) {
            EV_ERROR << "Inteiro inválido no conjunto: " << item.c_str() << " da string: " << s.c_str() << endl;
        } catch (const std::out_of_range& oor) {
            EV_ERROR << "Inteiro fora do intervalo no conjunto: " << item.c_str() << " da string: " << s.c_str() << endl;
        }
    }
}

void ResourceManager::initialize()
{
    EV_INFO << "Inicializando o módulo ResourceManager." << endl;

    // Lê os parâmetros do arquivo .ini
    std::string rb_str = par("initialResourceBlocks").stdstringValue();
    parseIntegerSet(rb_str, available_resource_blocks);

    std::string chs_str = par("ch_s_ids_str").stdstringValue();
    parseIntegerList(chs_str, ch_s_ids);

    std::string chd_str = par("ch_d_ids_str").stdstringValue();
    parseIntegerList(chd_str, ch_d_ids);

    // Configura a estrutura do grafo e os dados iniciais dos vértices
    // Em um cenário real, isso pode envolver a descoberta de outros módulos,
    // leitura de arquivos de configuração mais complexos, etc.
    setup_graph_and_data(); // Popula 'all_vertices' e define vizinhanças

    EV_INFO << "Estado inicial:" << endl;
    for (const auto& pair : all_vertices) {
        EV_INFO << "Vértice " << pair.first << ": alocado=" << (pair.second.allocated ? "sim" : "não")
                  << ", RB=" << (pair.second.allocated ? std::to_string(pair.second.assigned_rb).c_str() : "N/A") << endl;
    }
    std::string rbs_log_str;
    for (int rb_val : available_resource_blocks) rbs_log_str += std::to_string(rb_val) + " ";
    EV_INFO << "RBs disponíveis: " << (rbs_log_str.empty() ? "Nenhum" : rbs_log_str.c_str()) << endl;

    // Executa o algoritmo de alocação
    // Pode ser acionado por uma mensagem ou timer em cenários mais dinâmicos.
    // Aqui, executamos uma vez na inicialização.
    if (!ch_s_ids.empty() || !ch_d_ids.empty()) {
         resource_allocation_greedy_heuristic();
    } else {
        EV_WARN << "ch_s_ids e ch_d_ids estão ambos vazios. Pulando alocação de recursos." << endl;
    }

    EV_INFO << "\nEstado final após alocação inicial:" << endl;
    for (const auto& pair : all_vertices) {
        EV_INFO << "Vértice " << pair.first << ": alocado=" << (pair.second.allocated ? "sim" : "não")
                  << ", RB=" << (pair.second.allocated ? std::to_string(pair.second.assigned_rb).c_str() : "N/A") << endl;
    }
    rbs_log_str = "";
    if (available_resource_blocks.empty()) {
        rbs_log_str = "Nenhum";
    } else {
        for (int rb_val : available_resource_blocks) rbs_log_str += std::to_string(rb_val) + " ";
    }
    EV_INFO << "RBs restantes: " << rbs_log_str.c_str() << endl;
}

void ResourceManager::handleMessage(cMessage *msg)
{
    // Este módulo, como está, não espera mensagens.
    // Se precisasse reagendar o algoritmo ou responder a eventos, seria aqui.
    EV_WARN << "Mensagem recebida: " << msg->getName() << ". Nenhum manipulador específico implementado. Deletando." << endl;
    delete msg;
}

// Configura um grafo de exemplo.
// Em uma simulação OMNeT++ real, vértices e suas adjacências podem ser
// outros módulos e suas conexões, ou lidos de uma configuração mais complexa.
void ResourceManager::setup_graph_and_data() {
    all_vertices.clear();

    // Exemplo de criação de vértices (IDs 1 a 5)
    // Idealmente, os IDs viriam de uma fonte mais robusta ou seriam todos os IDs
    // mencionados em ch_s_ids, ch_d_ids e suas futuras listas de vizinhos.
    // Para este exemplo, vamos criar os vértices que sabemos que serão usados.
    std::set<int> all_known_ids;
    for(int id : ch_s_ids) all_known_ids.insert(id);
    for(int id : ch_d_ids) all_known_ids.insert(id);
    // Adicione IDs fixos se a topologia de exemplo os usa e eles não estão em ch_s/ch_d
    // Por exemplo, se o grafo tem vértices 1-5 e ch_s/ch_d só mencionam alguns.
    for(int i = 1; i <= 5; ++i) all_known_ids.insert(i); // Assumindo um grafo fixo 1-5

    for(int id : all_known_ids) {
        all_vertices[id] = Vertex(id);
    }


    // Definir adjacências (vizinhos) - Exemplo Fixo
    // Vértice 1 <-> Vértice 2
    if (all_vertices.count(1) && all_vertices.count(2)) {
        all_vertices.at(1).neighbors.push_back(2);
        all_vertices.at(2).neighbors.push_back(1);
    }
    // Vértice 2 <-> Vértice 3
    if (all_vertices.count(2) && all_vertices.count(3)) {
        all_vertices.at(2).neighbors.push_back(3);
        all_vertices.at(3).neighbors.push_back(2);
    }
    // Vértice 3 <-> Vértice 4
    if (all_vertices.count(3) && all_vertices.count(4)) {
        all_vertices.at(3).neighbors.push_back(4);
        all_vertices.at(4).neighbors.push_back(3);
    }
    // Vértice 4 <-> Vértice 5
    if (all_vertices.count(4) && all_vertices.count(5)) {
        all_vertices.at(4).neighbors.push_back(5);
        all_vertices.at(5).neighbors.push_back(4);
    }
    EV_INFO << "Configuração do grafo de exemplo concluída. Vértices definidos: " << all_vertices.size() << endl;
}

bool ResourceManager::has_unallocated_vertices_in_chs_or_chd() {
    for (int id : ch_s_ids) {
        auto it = all_vertices.find(id);
        if (it != all_vertices.end() && !it->second.allocated) {
            return true;
        }
    }
    for (int id : ch_d_ids) {
        auto it = all_vertices.find(id);
        if (it != all_vertices.end() && !it->second.allocated) {
            return true;
        }
    }
    return false;
}

void ResourceManager::resource_allocation_greedy_heuristic() {
    EV_INFO << "Iniciando Heurística Gulosa de Alocação de Recursos..." << endl;
    int x = 1;

    while (x <= 2 &&
           has_unallocated_vertices_in_chs_or_chd() &&
           !available_resource_blocks.empty()) {

        EV_DETAIL << "--- Passagem x = " << x << " ---" << endl; // Use EV_DETAIL para logs mais verbosos
        bool allocation_made_in_this_pass = false;

        std::set<int> target_vertex_id_set_temp;
        for (int id : ch_s_ids) target_vertex_id_set_temp.insert(id);
        for (int id : ch_d_ids) target_vertex_id_set_temp.insert(id);

        std::vector<int> target_vertices_to_process(target_vertex_id_set_temp.begin(), target_vertex_id_set_temp.end());
        // Opcional: ordenar target_vertices_to_process se uma ordem específica for necessária
        // std::sort(target_vertices_to_process.begin(), target_vertices_to_process.end());

        for (int vertex_id : target_vertices_to_process) {
            if (!all_vertices.count(vertex_id)) {
                EV_WARN << "Vértice ID " << vertex_id << " em target_vertices_to_process não encontrado em all_vertices." << endl;
                continue;
            }
            Vertex& current_vertex = all_vertices.at(vertex_id);

            if (current_vertex.allocated) {
                continue;
            }

            int chosen_rb_to_assign = -1;
            for (int current_rb : available_resource_blocks) {
                bool conflict_with_this_rb = false;
                for (int neighbor_id : current_vertex.neighbors) {
                    if (all_vertices.count(neighbor_id)) {
                        const Vertex& neighbor_vertex = all_vertices.at(neighbor_id);
                        if (neighbor_vertex.allocated && neighbor_vertex.assigned_rb == current_rb) {
                            conflict_with_this_rb = true;
                            break;
                        }
                    }
                }
                if (!conflict_with_this_rb) {
                    chosen_rb_to_assign = current_rb;
                    break;
                }
            }

            if (chosen_rb_to_assign != -1) {
                current_vertex.allocated = true;
                current_vertex.assigned_rb = chosen_rb_to_assign;
                EV_DETAIL << "Vértice " << current_vertex.id << " atribuído ao RB " << chosen_rb_to_assign << endl;

                available_resource_blocks.erase(chosen_rb_to_assign);
                allocation_made_in_this_pass = true;

                if (available_resource_blocks.empty()) {
                    EV_DETAIL << "Nenhum bloco de recurso restante." << endl;
                    break; // Sai do loop de vértices, pois não há mais RBs
                }
            }
        }

        if (!allocation_made_in_this_pass && x > 0) { // x sempre > 0 aqui
             EV_DETAIL << "Nenhuma alocação feita na passagem " << x << "." << endl;
        }
        x = x + 1;
    }

    // Log do status final do algoritmo
    if (x > 2 && has_unallocated_vertices_in_chs_or_chd() && !available_resource_blocks.empty()) {
        EV_INFO << "Algoritmo concluído (x > 2), mas vértices não alocados ou RBs podem permanecer." << endl;
    } else if (!has_unallocated_vertices_in_chs_or_chd()) {
        EV_INFO << "Algoritmo concluído: Todos os vértices alvo elegíveis foram alocados ou nenhum RB adequado foi encontrado para os restantes." << endl;
    } else if (available_resource_blocks.empty() && has_unallocated_vertices_in_chs_or_chd()) {
        EV_INFO << "Algoritmo concluído: Nenhum bloco de recurso disponível, mas ainda existem vértices alvo não alocados." << endl;
    } else if (available_resource_blocks.empty() && !has_unallocated_vertices_in_chs_or_chd()){
         EV_INFO << "Algoritmo concluído: Nenhum bloco de recurso disponível e todos os vértices alvo elegíveis foram alocados." << endl;
    } else {
         EV_INFO << "Algoritmo concluído (condição de parada x <= 2 atingida)." << endl;
    }
    EV_INFO << "--- Fim da Heurística Gulosa de Alocação de Recursos ---" << endl;
}