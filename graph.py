import matplotlib.pyplot as plt

def plot_all(lin, brute, quant):
    sizes = [x[0] for x in lin]

    linear = [x[1] for x in lin]
    brute_f = [x[1] for x in brute]
    quantum = [x[1] for x in quant]

    # Linear graph
    plt.figure()
    plt.plot(sizes, linear, marker='o')
    plt.title("Linear Search")
    plt.show()

    # Brute graph
    plt.figure()
    plt.plot(sizes, brute_f, marker='o')
    plt.title("Brute Force")
    plt.show()

    # Quantum graph
    plt.figure()
    plt.plot(sizes, quantum, marker='o')
    plt.title("Quantum Grover")
    plt.show()

    # Combined graph
    plt.figure()
    plt.plot(sizes, linear, marker='o', label="Linear")
    plt.plot(sizes, brute_f, marker='o', label="Brute")
    plt.plot(sizes, quantum, marker='o', label="Quantum")

    plt.legend()
    plt.title("Comparison")
    plt.show()