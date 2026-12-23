import sys

sys.setrecursionlimit(100000)

n, m, s = map(int, input().split())

graph = [[] for _ in range(n + 1)]
reversed_graph = [[] for _ in range(n + 1)]

for _ in range(m):
    u, v = map(int, input().split())

    graph[u].append(v)
    reversed_graph[v].append(u)

# Первый DFS
used = [False] * (n + 1)
order = []


def dfs(v):
    used[v] = True

    for u in graph[v]:
        if not used[u]:
            dfs(u)

    order.append(v)


for v in range(1, n + 1):
    if not used[v]:
        dfs(v)

# Второй DFS: поиск SCC
component = [-1] * (n + 1)


def dfs_reverse(v, cid):
    component[v] = cid

    for u in reversed_graph[v]:
        if component[u] == -1:
            dfs_reverse(u, cid)


count = 0

for v in reversed(order):
    if component[v] == -1:
        dfs_reverse(v, count)
        count += 1

# Сжатие графа
compressed = [set() for _ in range(count)]
indegree = [0] * count

for v in range(1, n + 1):
    for u in graph[v]:
        a = component[v]
        b = component[u]

        if a != b and b not in compressed[a]:
            compressed[a].add(b)
            indegree[b] += 1

# Подсчёт необходимых дорог
answer = 0

for i in range(count):
    if indegree[i] == 0 and i != component[s]:
        answer += 1

print(answer)