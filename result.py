from analysis import analyze
from graph import plot_all

def main():
    print("Running Project...\n")

    lin, brute, quant = analyze()
    plot_all(lin, brute, quant)

if __name__ == "__main__":
    main()