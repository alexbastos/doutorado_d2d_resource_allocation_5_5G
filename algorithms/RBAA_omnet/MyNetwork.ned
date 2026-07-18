package seu_projeto_omnet; // Mesmo pacote

import seu_projeto_omnet.ResourceManager; // Importa o módulo ResourceManager

network MyNetwork
{
    submodules:
        resourceManager: ResourceManager {
            // Parâmetros podem ser sobrescritos aqui ou no omnetpp.ini
        }
}