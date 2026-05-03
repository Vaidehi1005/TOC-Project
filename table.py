from linearsearch import run_linear
from bruteforce import run_bruteforce
from quantamgrover import run_quantum


def linear_table():
    data = run_linear()

    print("\n===== LINEAR SEARCH (P) TABLE =====\n")
    print("Size\tSteps\tTime")
    print("----------------------------------")

    for row in data:
        print(f"{row[0]}\t{row[1]}\t{row[2]}")

    print("\n==================================\n")


def bruteforce_table():
    data = run_bruteforce()

    print("\n===== BRUTE FORCE (NP) TABLE =====\n")
    print("Size\tSteps\tTime")
    print("----------------------------------")

    for row in data:
        print(f"{row[0]}\t{row[1]}\t{row[2]}")

    print("\n==================================\n")


def quantum_table():
    data = run_quantum()

    print("\n===== QUANTUM (GROVER) TABLE =====\n")
    print("Size\tIterations (√n)")
    print("----------------------------------")

    for row in data:
        print(f"{row[0]}\t{row[1]}")

    print("\n==================================\n")


def all_tables():
    linear_table()
    bruteforce_table()
    quantum_table()


if __name__ == "__main__":
    all_tables()