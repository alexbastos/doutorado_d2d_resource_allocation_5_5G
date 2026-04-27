def plot_reliability():
    plt.figure(figsize=(8, 5))
    # PDR (%) para 4000B
    pdr_graba = [100, 100, 99.8, 99.2, 98.0, 96.5]
    pdr_maxci = [100, 98, 92, 75, 55, 38]
    
    plt.plot(UE_COUNTS, pdr_graba, 'g-o', label='GRABA (Deterministic)')
    plt.plot(UE_COUNTS, pdr_maxci, 'r--x', label='MAXCI (Best-Effort)')
    
    plt.axhline(y=95, color='gray', linestyle=':', label='5.5G Reliability Threshold')
    plt.title("Packet Delivery Ratio (PDR) - 4000B Payload")
    plt.xlabel("Number of UEs")
    plt.ylabel("PDR (%)")
    plt.legend()
    plt.grid(True)
    plt.show()

plot_reliability()