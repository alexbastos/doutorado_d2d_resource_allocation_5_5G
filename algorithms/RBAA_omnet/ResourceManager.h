#ifndef __SEU_PROJETO_OMNET_RESOURCEMANAGER_H_ // Substitua pelo nome do seu pacote
#define __SEU_PROJETO_OMNET_RESOURCEMANAGER_H_

#include <omnetpp.h>
#include <vector>
#include <set>
#include <map>
#include <string>
#include <algorithm> // Para std::sort se usado

using namespace omnetpp;

// Estrutura para um vértice (dispositivo móvel)
struct Vertex {
    int id;
    bool allocated;
    int assigned_rb; // -1 se não atribuído, caso contrário o ID do RB
    std::vector<int> neighbors; // IDs dos vértices adjacentes (IDs abstratos)

    Vertex(int _id = 0) : id(_id), allocated(false), assigned_rb(-1) {}
    Vertex(const Vertex& other) = default;
    Vertex& operator=(const Vertex& other) = default;
};

class ResourceManager : public cSimpleModule
{
  private:
    std::map<int, Vertex> all_vertices;
    std::vector<int> ch_s_ids;
    std::vector<int> ch_d_ids;
    std::set<int> available_resource_blocks;

    // Funções auxiliares para parsear parâmetros string
    void parseIntegerList(const std::string& s, std::vector<int>& vec);
    void parseIntegerSet(const std::string& s, std::set<int>& set_val);

    // Lógica principal do algoritmo
    void resource_allocation_greedy_heuristic();
    bool has_unallocated_vertices_in_chs_or_chd();

    // Configuração do grafo de exemplo
    void setup_graph_and_data();

  protected:
    virtual void initialize() override;
    virtual void handleMessage(cMessage *msg) override;
    // virtual void finish() override; // Para coletar estatísticas ao final, se necessário
};

#endif // __SEU_PROJETO_OMNET_RESOURCEMANAGER_H_