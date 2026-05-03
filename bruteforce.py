import time

def run_bruteforce():
    sizes = [5, 10, 20]
    results = []

    for n in sizes:
        arr = list(range(1, n+1))
        target = n

        steps = 0
        start = time.time()

        for i in range(len(arr)):
            steps += 1
            if arr[i] == target:
                pass  # still checks all

        end = time.time()
        results.append((n, steps, end - start))

    return results