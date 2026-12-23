from collections import deque
from typing import Callable, Sequence, Union

Cell = Union[str, int]


class Solution:
    def numIslands(self, grid: Sequence[Sequence[Cell]]) -> int:
        if not grid or not grid[0]:
            return 0
        rows, cols = len(grid), len(grid[0])
        seen = [bytearray(cols) for _ in range(rows)]
        count = 0
        for i in range(rows):
            for j in range(cols):
                if seen[i][j] or grid[i][j] not in ("1", 1):
                    continue
                count += 1
                seen[i][j] = 1
                queue = deque([(i, j)])
                while queue:
                    r, c = queue.popleft()
                    for x, y in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                        if not (0 <= x < rows and 0 <= y < cols):
                            continue
                        if not seen[x][y] and grid[x][y] in ("1", 1):
                            seen[x][y] = 1
                            queue.append((x, y))
        return count


def num_islands_stream(rows: int, cols: int, get: Callable[[int, int], Cell]) -> int:
    """Читает карту по одной клетке. Принимает 0 и 1 как числа или строки."""
    previous = [-1] * cols  # -1 обозначает воду.
    active = total = 0

    def find(label: int) -> int:
        while label != parent[label]:
            parent[label] = parent[parent[label]]
            label = parent[label]
        return label

    for i in range(rows):
        parent = list(range(active))
        size = [1] * active
        current = [-1] * cols
        for j in range(cols):
            if get(i, j) not in ("1", 1):
                continue
            left = current[j - 1] if j else -1
            above = previous[j]
            if left == above == -1:
                current[j] = len(parent)
                parent.append(len(parent))
                size.append(1)
                total += 1
            elif left == -1 or above == -1:
                current[j] = max(left, above)  # Единственная метка суши.
            else:
                a, b = find(left), find(above)
                if a != b:
                    if size[a] < size[b]:
                        a, b = b, a
                    parent[b] = a
                    size[a] += size[b]
                    total -= 1  # Два ранее посчитанных острова соединились.
                current[j] = a

        labels = {}
        for j, label in enumerate(current):
            if label != -1:
                current[j] = labels.setdefault(find(label), len(labels))
        previous = current
        active = len(labels)
    return total
