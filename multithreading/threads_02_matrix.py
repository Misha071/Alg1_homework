from concurrent.futures import ThreadPoolExecutor
from operator import mul
from random import Random
from threading import Barrier
from time import perf_counter

THREADS = [1, 2, 4, 8]
SIZES = [100, 300, 500]


def multiply_rows(a, columns, start, stop):
    rows = []
    for i in range(start, stop):
        # Каждый элемент строки C равен скалярному произведению строки A и столбца B.
        row = [sum(map(mul, a[i], column)) for column in columns]
        rows.append(row)
    return rows


def sequential(a, b):
    columns = list(zip(*b))
    return multiply_rows(a, columns, 0, len(a))


def parallel(a, b, threads):
    n = len(a)
    columns = list(zip(*b))
    threads = min(threads, n)
    barrier = Barrier(threads)

    def worker(i):
        first = i * n // threads
        last = (i + 1) * n // threads
        barrier.wait()  # Все потоки начинают со своих строк.
        return multiply_rows(a, columns, first, last)

    with ThreadPoolExecutor(max_workers=threads) as pool:
        # map выдаёт блоки в порядке их номеров, даже если потоки завершились иначе.
        result = []
        for block in pool.map(worker, range(threads)):
            result.extend(block)
    return result


def main():
    rng = Random(42)
    for n in SIZES:
        a = [[rng.randrange(11) for _ in range(n)] for _ in range(n)]
        b = [[rng.randrange(11) for _ in range(n)] for _ in range(n)]

        print(f'Matrix size = {n} x {n}', flush=True)
        start = perf_counter()
        answer = sequential(a, b)
        base = perf_counter() - start

        print(f'Sequential = {base:.4f} s')
        print('Threads | Time (s) | Speedup | Correct')
        for t in THREADS:
            start = perf_counter()
            result = parallel(a, b, t)
            elapsed = perf_counter() - start
            correct = result == answer
            print(f'{t:7} | {elapsed:8.4f} | {base / elapsed:7.3f} | {correct}', flush=True)
            assert correct
        print()


if __name__ == '__main__':
    main()
