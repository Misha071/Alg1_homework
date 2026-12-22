import sys

input = sys.stdin.readline

n, m = map(int, input().split())
N = 1 << n

a = list(map(int, input().split()))

tree = [0] * N + a

# Построение дерева снизу вверх
level = N >> 1
use_or = True

while level:
    if use_or:
        for i in range(level, level * 2):
            tree[i] = tree[2 * i] | tree[2 * i + 1]
    else:
        for i in range(level, level * 2):
            tree[i] = tree[2 * i] ^ tree[2 * i + 1]

    use_or = not use_or
    level >>= 1

answers = []

for _ in range(m):
    p, b = map(int, input().split())

    i = N + p - 1
    tree[i] = b

    i >>= 1
    use_or = True

    while i:
        if use_or:
            tree[i] = tree[2 * i] | tree[2 * i + 1]
        else:
            tree[i] = tree[2 * i] ^ tree[2 * i + 1]

        use_or = not use_or
        i >>= 1

    answers.append(str(tree[1]))

sys.stdout.write("\n".join(answers))