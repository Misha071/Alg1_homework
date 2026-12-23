from collections import deque
from string import ascii_lowercase


def solve(words):
    graph = {c: [] for c in ascii_lowercase}
    indegree = {c: 0 for c in ascii_lowercase}

    # Построение графа
    for i in range(len(words) - 1):
        first = words[i]
        second = words[i + 1]

        if len(first) > len(second) and first.startswith(second):
            return "Impossible"

        for a, b in zip(first, second):
            if a != b:
                if b not in graph[a]:
                    graph[a].append(b)
                    indegree[b] += 1
                break

    # Топологическая сортировка
    queue = deque()

    for v in ascii_lowercase:
        if indegree[v] == 0:
            queue.append(v)

    result = []

    while queue:
        v = queue.popleft()
        result.append(v)

        for u in graph[v]:
            indegree[u] -= 1

            if indegree[u] == 0:
                queue.append(u)

    if len(result) != 26:
        return "Impossible"

    return "".join(result)


n = int(input())
words = [input() for _ in range(n)]

print(solve(words))