import sys
from math import isqrt


# Дополнительные суммы по группам соседних ячеек в длинных строках.
GROUP = 32


def build(p, block):
    # Дополняем плоскость пустыми ячейками до квадрата со стороной 2^k.
    size = 1
    while size * block < len(p):
        size *= 2

    rows = [[0] * size for _ in range(size)]
    for x, y in enumerate(p):
        rows[x // block][y // block] += 1

    # Строим KD-дерево от листьев к корню.
    levels = []
    while True:
        w, h = len(rows), len(rows[0])
        groups = []
        if h >= 4 * GROUP:
            for row in rows:
                groups.append([sum(row[i:i + GROUP]) for i in range(0, h, GROUP)])
        levels.append((rows, groups))
        if w == h == 1:
            return levels

        # Склеиваем строки попарно и меняем оси местами.
        # Ячейка (x, y) переходит в родителя (y, x // 2).
        parent = [[0] * (w // 2) for _ in range(h)]
        for x in range(0, w, 2):
            a, b = rows[x], rows[x + 1]
            for y in range(h):
                parent[y][x // 2] = a[y] + b[y]
        rows = parent


def row_sum(rows, groups, x, left, right):
    row = rows[x]
    if right - left < 4 * GROUP:
        return sum(row[left:right])
    # Целые группы берём по готовым суммам, два края считаем отдельно.
    a = (left + GROUP - 1) // GROUP
    b = right // GROUP
    return (sum(row[left:a * GROUP]) + sum(groups[x][a:b])
            + sum(row[b * GROUP:right]))


def strip(arr, left, right, low, high):
    # При округлении наружу лишнюю полосу нужно вычесть.
    sign = 1
    if left > right:
        left, right = right, left
        sign = -1
    count = 0
    for v in arr[left:right]:
        if low <= v < high:
            count += 1
    return sign * count


def query(p, q, levels, block, x1, x2, y1, y2):
    # Все интервалы полуоткрытые, правая граница не входит.
    if x2 - x1 <= block:
        return strip(p, x1, x2, y1, y2)
    if y2 - y1 <= block:
        return strip(q, y1, y2, x1, x2)

    # Округляем границы до ближайших линий сетки листьев.
    half = block // 2
    l, r = (x1 + half) // block, (x2 + half) // block
    d, u = (y1 + half) // block, (y2 + half) // block

    # Сначала исправляем границы по x при исходном диапазоне y.
    # Затем по y при уже округлённом диапазоне x, чтобы не задвоить углы.
    ans = strip(p, x1, l * block, y1, y2) + strip(p, r * block, x2, y1, y2)
    ans += strip(q, y1, d * block, l * block, r * block)
    ans += strip(q, u * block, y2, l * block, r * block)

    # Выровненный прямоугольник поднимаем от листьев к корню.
    for rows, groups in levels:
        if l >= r or d >= u:
            break
        # Строки без пары внутри прямоугольника учитываем прямо сейчас.
        if l % 2:
            ans += row_sum(rows, groups, l, d, u)
        if r % 2:
            ans += row_sum(rows, groups, r - 1, d, u)
        # Оставшиеся строки образуют полные пары. У родителя оси меняются.
        l, r, d, u = d, u, (l + 1) // 2, r // 2
    return ans


def move_points(rows, x1, x2, y1, y2):
    a, b = rows[x1], rows[x2]
    a[y1] -= 1
    b[y2] -= 1
    a[y2] += 1
    b[y1] += 1


def swap(p, q, levels, block, i, j):
    a, b = q[i], q[j]
    q[i], q[j] = b, a
    p[a], p[b] = j, i
    x1, x2 = a // block, b // block
    y1, y2 = i // block, j // block
    for rows, groups in levels:
        # В одной строке или одном столбце обмен не меняет счётчики.
        if x1 == x2 or y1 == y2:
            break
        move_points(rows, x1, x2, y1, y2)
        if groups:
            move_points(groups, x1, x2, y1 // GROUP, y2 // GROUP)
        x1, x2, y1, y2 = y1, y2, x1 // 2, x2 // 2


def main():
    read = sys.stdin.buffer.readline
    n, m = map(int, read().split())
    pos_a = [0] * (n + 1)
    for x, v in enumerate(map(int, read().split())):
        pos_a[v] = x

    # Для каждой точки (x, y) храним p[x] = y и q[y] = x.
    q = [pos_a[v] for v in map(int, read().split())]
    p = [0] * n
    for y, x in enumerate(q):
        p[x] = y

    block = max(1, isqrt(n) // 4)
    levels = build(p, block)
    out = []
    for _ in range(m):
        op = list(map(int, read().split()))
        if op[0] == 1:
            _, la, ra, lb, rb = op
            out.append(str(query(p, q, levels, block, la - 1, ra, lb - 1, rb)))
        else:
            swap(p, q, levels, block, op[1] - 1, op[2] - 1)
    sys.stdout.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    main()
