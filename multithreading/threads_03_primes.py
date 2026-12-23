from concurrent.futures import ThreadPoolExecutor
from math import isqrt
from threading import Barrier
from time import perf_counter

THREADS = [1, 2, 4, 8]
LIMITS = [1_000_000, 5_000_000, 10_000_000]


def sieve(n):
    flags = bytearray([1]) * (n + 1)
    flags[0] = 0
    if n > 0:
        flags[1] = 0

    for p in range(2, isqrt(n) + 1):
        if flags[p]:
            # Вычёркиваем p², p² + p, p² + 2p и так далее.
            multiples = range(p * p, n + 1, p)
            flags[p * p::p] = bytes(len(multiples))
    return flags


def sequential(n):
    return sieve(n).count(1)


def count_segment(start, stop, primes):
    # Поток хранит флаги только для чисел от start до stop - 1.
    flags = bytearray([1]) * (stop - start)
    for p in primes:
        if p * p >= stop:
            break
        first = max(p * p, ((start + p - 1) // p) * p)
        multiples = range(first, stop, p)
        flags[first - start::p] = bytes(len(multiples))
    return flags.count(1)


def parallel(n, threads):
    if n < 2:
        return 0

    small = sieve(isqrt(n))
    primes = [p for p in range(2, len(small)) if small[p]]
    size = n - 1  # Количество чисел от 2 до n включительно.
    threads = min(threads, size)
    barrier = Barrier(threads)

    def worker(i):
        start = 2 + i * size // threads
        stop = 2 + (i + 1) * size // threads
        barrier.wait()
        return count_segment(start, stop, primes)

    with ThreadPoolExecutor(max_workers=threads) as pool:
        return sum(pool.map(worker, range(threads)))


def main():
    for n in LIMITS:
        print(f'N = {n:,}')
        start = perf_counter()
        answer = sequential(n)
        base = perf_counter() - start

        print(f'Primes = {answer:,}')
        print(f'Sequential = {base:.4f} s')
        print('Threads | Time (s) | Speedup | Correct')
        for t in THREADS:
            start = perf_counter()
            result = parallel(n, t)
            elapsed = perf_counter() - start
            print(f'{t:7} | {elapsed:8.4f} | {base / elapsed:7.3f} | {result == answer}')
            assert result == answer
        print()


if __name__ == '__main__':
    main()
