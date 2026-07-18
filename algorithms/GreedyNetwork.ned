package simu5g.simulations.NR.greedy;

import simu5g.src.stack.mac.scheduling_module.LTEResourceGreedy;

network GreedyNetwork
{
    submodules:
        GreedyResourceManager: GreedyResourceManager {
            // Parâmetros podem ser sobrescritos aqui ou no omnetpp.ini
        }
}