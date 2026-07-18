Here is the C++ code adapted to be used as a simple module in the OMNeT++ framework.

This code assumes that:

- The "vertices" (mobile devices) are managed as data structures within this ResourceManager module. They are not separate OMNeT++ modules in this adaptation.
- The ch(s) and ch(d) lists, as well as the initial resource blocks, are provided as parameters to the OMNeT++ module.
- The graph topology (which vertices are neighbors of which) is configured within the module, for example, in a setup function. In a more complex scenario, this could be dynamic or read from a more elaborate configuration.
- The allocation algorithm is executed once during the module initialization phase.

1. NED File (ResourceManager.ned)
Create a file named ResourceManager.ned (or similar) in your OMNeT++ project directory.

How to Build and Run:

- Place the .ned, .h, and .cc files in the appropriate directories of your OMNeT++ project.
- Make sure that the package your_omnet_project; at the top of the NED files and the #ifndef __YOUR_OMNET_PROJECT_... in the header match your project's structure.
- Compile your OMNeT++ project.
- Run the simulation using the configured omnetpp.ini file.
- The algorithm execution logs will appear in the OMNeT++ console (or in the log file, depending on your configuration). EV_INFO is generally visible by default, while EV_DETAIL may require configuration to be displayed.