import sys
from decimal import Decimal, getcontext

MOD = 998244353
WIDTH = 24

ctx = getcontext()
ctx.Emax = 10**8


# Умножение многочленов
def multiply(a, b):
    length = len(a) + len(b) - 1

    ctx.prec = WIDTH * (length + 1)

    x = Decimal("".join(
        f"{v:024d}" for v in reversed(a)
    ))

    y = Decimal("".join(
        f"{v:024d}" for v in reversed(b)
    ))

    s = format(x * y, "f").zfill(WIDTH * length)

    return [
        int(s[i:i + WIDTH]) % MOD
        for i in range(len(s) - WIDTH, -1, -WIDTH)
    ]


# Обращение многочлена методом Ньютона
def polynomial_inverse(a):
    b = [1]

    while len(b) < len(a):
        k = len(b)
        m = min(2 * k, len(a))

        error = multiply(a[:m], b)[k:m]
        correction = multiply(b, error)

        b.extend(
            (-x) % MOD
            for x in correction[:m - k]
        )

    return b


data = list(map(int, sys.stdin.buffer.read().split()))

t = data[0]
queries = data[1:]

N = max(queries)
K = N // 2

# Обратные числа по модулю
inv = [0] * (2 * K + 1)

if K > 0:
    inv[1] = 1

for i in range(2, 2 * K + 1):
    inv[i] = MOD - MOD // i * inv[MOD % i] % MOD

# Вероятности возвращения через 2i шагов
a = [1] * (K + 1)

for i in range(1, K + 1):
    ratio = (2 * i - 1) * inv[2 * i] % MOD
    a[i] = a[i - 1] * ratio * ratio % MOD

# Обратная производящая функция
b = polynomial_inverse(a)

# Предварительно вычисляем ответы
answer = [0] * (N + 1)

probability = 0
expected = 0

for i in range(N + 1):
    if i % 2 == 0:
        probability = (
            probability + b[i // 2]
        ) % MOD

    expected = (expected + probability) % MOD

    answer[i] = expected

print("\n".join(str(answer[n]) for n in queries))