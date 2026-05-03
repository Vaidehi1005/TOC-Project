from linearsearch import run_linear
from bruteforce import run_bruteforce
from quantamgrover import run_quantum

def analyze():
    lin = run_linear()
    brute = run_bruteforce()
    quant = run_quantum()

    print("\n========== LINEAR SEARCH ==========")
    print("Size\tSteps\tTime")
    for r in lin:
        print(f"{r[0]}\t{r[1]}\t{r[2]}")

    print("\n========== BRUTE FORCE ==========")
    print("Size\tSteps\tTime")
    for r in brute:
        print(f"{r[0]}\t{r[1]}\t{r[2]}")

    print("\n========== QUANTUM ==========")
    print("Size\tIterations")
    for r in quant:
        print(f"{r[0]}\t{r[1]}")

    return lin, brute, quant