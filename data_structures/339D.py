n, m = map(int, input().split())
N = 2 ** n

a = list(map(int, input().split()))

tree = [0] * (4 * N)


def build(v, tl, tr, h):
    if tl == tr:
        tree[v] = a[tl]
        return

    tm = (tl + tr) // 2

    build(2 * v, tl, tm, h - 1)
    build(2 * v + 1, tm + 1, tr, h - 1)

    if h % 2 == 1:
        tree[v] = tree[2 * v] | tree[2 * v + 1]
    else:
        tree[v] = tree[2 * v] ^ tree[2 * v + 1]


def update(v, tl, tr, pos, new_value, h):
    if tl == tr:
        tree[v] = new_value
        return

    tm = (tl + tr) // 2

    if pos <= tm:
        update(2 * v, tl, tm, pos, new_value, h - 1)
    else:
        update(2 * v + 1, tm + 1, tr, pos, new_value, h - 1)

    if h % 2 == 1:
        tree[v] = tree[2 * v] | tree[2 * v + 1]
    else:
        tree[v] = tree[2 * v] ^ tree[2 * v + 1]


build(1, 0, N - 1, n)

for _ in range(m):
    p, b = map(int, input().split())

    update(1, 0, N - 1, p - 1, b, n)

    print(tree[1])