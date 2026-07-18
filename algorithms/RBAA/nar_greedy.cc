// NAR-G (Greedy)
// Alex Vidigal Bastos
// PhD in Electrical Engineering, UFMG
// Professor: Diógenes Cecílio da Silva Júnior

#include <iostream>
#include <vector>
#include <set>
#include <map>
#include <string>
#include <algorithm> // Para std::any_of, std::find, std::set_union, std::sort

// Define uma estrutura para um vértice (dispositivo móvel)
struct Vertex {
    int id;
    bool allocated;
    int assigned_rb; // -1 se não atribuído, caso contrário, o ID do RB
    std::vector<int> neighbors; // IDs dos vértices adjacentes

    Vertex(int _id = 0) : id(_id), allocated(false), assigned_rb(-1) {}
};

// Função para verificar se algum vértice em ch_s ou ch_d não está alocado
bool has_unallocated_vertices_in_chs_or_chd(
    const std::vector<int>& ch_s_ids,
    const std::vector<int>& ch_d_ids,
    const std::map<int, Vertex>& vertices) {

    for (int id : ch_s_ids) {
        if (vertices.count(id) && !vertices.at(id).allocated) {
            return true;
        }
    }
    for (int id : ch_d_ids) {
        if (vertices.count(id) && !vertices.at(id).allocated) {
            return true;
        }
    }
    return false;
}

/**
 * @brief Aloca recursos usando uma heurística gulosa.
 *
 * @param ch_s_ids IDs dos vértices filhos de 's'.
 * @param ch_d_ids IDs dos vértices filhos de 'd'.
 * @param all_vertices Mapa de todos os objetos Vertex (ID -> Vertex). Modificado pela função.
 * @param resource_blocks Conjunto de blocos de recursos disponíveis (RB). Modificado pela função.
 */
void resource_allocation_greedy_heuristic(
    const std::vector<int>& ch_s_ids,
    const std::vector<int>& ch_d_ids,
    std::map<int, Vertex>& all_vertices,
    std::set<int>& resource_blocks) {

    int x = 1; // Contador de passos do algoritmo

    // Condição do loop: ch(s) ou ch(d) contêm vértices não alocados, x <= 2, e há RBs disponíveis
    while (x <= 2 &&
           has_unallocated_vertices_in_chs_or_chd(ch_s_ids, ch_d_ids, all_vertices) &&
           !resource_blocks.empty()) {

        std::cout << "--- Passagem x = " << x << " ---" << std::endl;
        bool allocation_made_in_this_pass = false;

        // Cria uma lista combinada e única de IDs de vértices de ch_s e ch_d para iterar.
        // A ordem de processamento pode influenciar o resultado em algoritmos gulosos.
        std::set<int> target_vertex_id_set_temp;
        for (int id : ch_s_ids) target_vertex_id_set_temp.insert(id);
        for (int id : ch_d_ids) target_vertex_id_set_temp.insert(id);
        
        std::vector<int> target_vertices_to_process(target_vertex_id_set_temp.begin(), target_vertex_id_set_temp.end());
        // Opcional: ordenar os vértices se uma política de prioridade for desejada.
        // std::sort(target_vertices_to_process.begin(), target_vertices_to_process.end());


        for (int vertex_id : target_vertices_to_process) {
            if (!all_vertices.count(vertex_id)) {
                // Vértice listado em ch_s_ids ou ch_d_ids não existe em all_vertices.
                // Isso pode indicar um problema de dados de entrada.
                std::cerr << "Aviso: Vértice com ID " << vertex_id << " listado em ch_s/ch_d não encontrado em all_vertices." << std::endl;
                continue;
            }

            Vertex& current_vertex = all_vertices.at(vertex_id);

            if (current_vertex.allocated) {
                continue; // Vértice já alocado, pular.
            }

            // Tenta atribuir um bloco de recurso 'i' de 'resource_blocks'.
            // O pseudocódigo diz "o bloco de recurso i". Como 'RB' é um conjunto,
            // iteramos pelos RBs disponíveis e pegamos o primeiro que satisfaz a condição.
            int chosen_rb_to_assign = -1; // Nenhum RB escolhido ainda

            for (int current_rb : resource_blocks) { // Itera sobre os RBs disponíveis
                bool conflict_with_this_rb = false;
                // Verifica se "Nenhum vértice adjacente a v usa o bloco de recurso i"
                for (int neighbor_id : current_vertex.neighbors) {
                    if (all_vertices.count(neighbor_id)) { // Verifica se o vizinho existe
                        const Vertex& neighbor_vertex = all_vertices.at(neighbor_id);
                        if (neighbor_vertex.allocated && neighbor_vertex.assigned_rb == current_rb) {
                            conflict_with_this_rb = true; // Conflito encontrado
                            break; 
                        }
                    }
                }

                if (!conflict_with_this_rb) {
                    chosen_rb_to_assign = current_rb; // Encontrou um RB adequado
                    break; // Para de procurar outros RBs para este vértice nesta passagem
                }
            }

            if (chosen_rb_to_assign != -1) {
                // "atribuir o bloco de recurso i ao vértice v"
                current_vertex.allocated = true;
                current_vertex.assigned_rb = chosen_rb_to_assign;
                std::cout << "Vértice " << current_vertex.id << " atribuído ao RB " << chosen_rb_to_assign << std::endl;

                // "retirar i de RB"
                resource_blocks.erase(chosen_rb_to_assign);
                allocation_made_in_this_pass = true;

                if (resource_blocks.empty()) {
                    std::cout << "Nenhum bloco de recurso restante." << std::endl;
                    break; // Sai do loop de vértices, pois não há mais RBs.
                }
            }
        } // Fim do loop sobre target_vertices_to_process

        if (!allocation_made_in_this_pass) {
             std::cout << "Nenhuma alocação feita na passagem " << x << "." << std::endl;
        }
        
        x = x + 1; // Incrementar o contador de passes
    } // Fim do loop while

    // Mensagens de finalização
    if (x > 2 && has_unallocated_vertices_in_chs_or_chd(ch_s_ids, ch_d_ids, all_vertices) && !resource_blocks.empty()) {
        std::cout << "Algoritmo concluído (x > 2), mas vértices não alocados ou RBs podem permanecer." << std::endl;
    } else if (!has_unallocated_vertices_in_chs_or_chd(ch_s_ids, ch_d_ids, all_vertices)) {
        std::cout << "Algoritmo concluído: Todos os vértices alvo foram alocados ou nenhum RB adequado foi encontrado para os restantes." << std::endl;
    } else if (resource_blocks.empty() && has_unallocated_vertices_in_chs_or_chd(ch_s_ids, ch_d_ids, all_vertices)) {
        std::cout << "Algoritmo concluído: Nenhum bloco de recurso disponível, mas ainda existem vértices não alocados." << std::endl;
    } else if (resource_blocks.empty() && !has_unallocated_vertices_in_chs_or_chd(ch_s_ids, ch_d_ids, all_vertices)){
         std::cout << "Algoritmo concluído: Nenhum bloco de recurso disponível e todos os vértices alvo foram alocados." << std::endl;
    }
     std::cout << "--- Fim do Algoritmo de Alocação de Recursos ---" << std::endl;
}

// Função auxiliar para configurar um cenário de grafo de exemplo
void setup_example_graph_and_data(
    std::map<int, Vertex>& vertices_map,
    std::vector<int>& ch_s_vertex_ids,
    std::vector<int>& ch_d_vertex_ids) {
    
    // Criar vértices
    vertices_map[1] = Vertex(1);
    vertices_map[2] = Vertex(2);
    vertices_map[3] = Vertex(3);
    vertices_map[4] = Vertex(4);
    vertices_map[5] = Vertex(5);

    // Definir ch(s) e  
    // O "Vertex = mobile device being child of s and d".
    // Isso pode ser uma descrição do tipo de vértice, ou uma condição para 'v'.
    // A condição do loop While "ch(s), ch(d) contains unallocated vertices" sugere
    // que qualquer vértice não alocado em ch(s) OU ch(d) mantém o loop.
    // Portanto, o algoritmo iterará sobre a união dos vértices em ch(s) e ch(d).
    //ch_s_vertex_ids = {1, 2, 3};
    //ch_d_vertex_ids = {3, 4, 5}; // Vértice 3 é comum a ambos

    ch_s_vertex_ids.clear();
    ch_s_vertex_ids.push_back(1);
    ch_s_vertex_ids.push_back(2);
    ch_s_vertex_ids.push_back(3);
    

    ch_d_vertex_ids.clear(); // Vértice 3 é comum a ambos
    ch_d_vertex_ids.push_back(3);
    ch_d_vertex_ids.push_back(4);
    ch_d_vertex_ids.push_back(5);

    // Definir adjacências (vizinhos)
    // Vértice 1 <-> Vértice 2
    vertices_map[1].neighbors.push_back(2);
    vertices_map[2].neighbors.push_back(1);

    // Vértice 2 <-> Vértice 3
    vertices_map[2].neighbors.push_back(3);
    vertices_map[3].neighbors.push_back(2);

    // Vértice 3 <-> Vértice 4
    vertices_map[3].neighbors.push_back(4);
    vertices_map[4].neighbors.push_back(3);

    // Vértice 4 <-> Vértice 5
    vertices_map[4].neighbors.push_back(5);
    vertices_map[5].neighbors.push_back(4);
}


int main() {
    std::map<int, Vertex> all_vertex_objects;
    std::vector<int> ch_s_ids_list;
    std::vector<int> ch_d_ids_list;

    // Configurar dados de exemplo:
    setup_example_graph_and_data(all_vertex_objects, ch_s_ids_list, ch_d_ids_list);

    // Blocos de Recursos Iniciais (RB)
    //std::set<int> available_resource_blocks = {25, 26, 27}; 
    //std::set<int> available_resource_blocks = {25};
    
    int RB = 25;

    std::set<int> available_resource_blocks;
    for (int i = 1; i <= RB; ++i) 
        available_resource_blocks.insert(i);

    std::cout << "Estado Inicial:" << std::endl;
    for (const auto& pair : all_vertex_objects) {
        std::cout << "Vértice " << pair.first << ": alocado=" << (pair.second.allocated ? "sim" : "não")
                  << ", RB=" << (pair.second.allocated ? std::to_string(pair.second.assigned_rb) : "N/A") << std::endl;
    }
    std::cout << "RBs disponíveis: ";
    for (int rb : available_resource_blocks) std::cout << rb << " ";
    std::cout << std::endl << std::endl;

    // Executar o algoritmo de alocação
    resource_allocation_greedy_heuristic(ch_s_ids_list, ch_d_ids_list, all_vertex_objects, available_resource_blocks);

    std::cout << "\nEstado Final:" << std::endl;
    for (const auto& pair : all_vertex_objects) {
        std::cout << "Vértice " << pair.first << ": alocado=" << (pair.second.allocated ? "sim" : "não")
                  << ", RB=" << (pair.second.allocated ? std::to_string(pair.second.assigned_rb) : "N/A") << std::endl;
    }
    std::cout << "RBs restantes: ";
    if (available_resource_blocks.empty()) {
        std::cout << "Nenhum";
    } else {
        for (int rb : available_resource_blocks) std::cout << rb << " ";
    }
    std::cout << std::endl;

    return 0;
}