from array import array
from concurrent.futures import ThreadPoolExecutor
from random import Random
from threading import Barrier
from time import perf_counter

THREADS = [1, 2, 4, 8]


def statistics(a, start, stop, left, right):
    total = count = 0
    low = high = a[start]

    for i in range(start, stop):
        x = a[i]
        total += x
        if x < low:
            low = x
        if x > high:
            high = x
        if left <= x <= right:
            count += 1

    return total, low, high, count


def sequential(a, left, right):
    return statistics(a, 0, len(a), left, right)


def parallel(a, left, right, threads):
    n = len(a)
    threads = min(threads, n)
    barrier = Barrier(threads)

    def worker(i):
        # Передаём границы части, сам массив остаётся общим.
        start = i * n // threads
        stop = (i + 1) * n // threads
        barrier.wait()  # Ждём, пока все потоки будут готовы.
        return statistics(a, start, stop, left, right)

    with ThreadPoolExecutor(max_workers=threads) as pool:
        parts = list(pool.map(worker, range(threads)))

    sums, minima, maxima, counts = zip(*parts)
    return sum(sums), min(minima), max(maxima), sum(counts)


def main():
    n = 5_000_000
    left, right = -100, 100
    rng = Random(42)
    a = array('i', (rng.randrange(-1000, 1001) for _ in range(n)))

    print(f'Array size = {n:,}    Range = [{left}, {right}]')
    start = perf_counter()
    answer = sequential(a, left, right)
    base = perf_counter() - start

    print('Sum, min, max, count =', answer)
    print(f'Sequential = {base:.4f} s')
    print('Threads | Time (s) | Speedup | Correct')
    for t in THREADS:
        start = perf_counter()
        result = parallel(a, left, right, t)
        elapsed = perf_counter() - start
        print(f'{t:7} | {elapsed:8.4f} | {base / elapsed:7.3f} | {result == answer}')
        assert result == answer


if __name__ == '__main__':
    main()
