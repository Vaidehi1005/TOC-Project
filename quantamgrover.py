import math

def run_quantum():
    sizes = [5, 10, 20]
    results = []

    for n in sizes:
        steps = int(math.sqrt(n))  # Grover logic
        results.append((n, steps))

    return results