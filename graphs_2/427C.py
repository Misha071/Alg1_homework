import sys

input = sys.stdin.readline

MOD = 10**9 + 7

n = int(input())
cost = [0] + list(map(int, input().split()))
m = int(input())

graph = [[] for _ in range(n + 1)]
reversed_graph = [[] for _ in range(n + 1)]

for _ in range(m):
    u, v = map(int, input().split())

    graph[u].append(v)
    reversed_graph[v].append(u)

# Первый DFS
used = [False] * (n + 1)
order = []

for start in range(1, n + 1):
    if used[start]:
        continue

    stack = [start]

    while stack:
        v = stack.pop()

        if v < 0:
            order.append(-v)
            continue

        if used[v]:
            continue

        used[v] = True
        stack.append(-v)

        for u in graph[v]:
            if not used[u]:
                stack.append(u)

# Второй DFS
used = [False] * (n + 1)

total = 0
ways = 1

for start in reversed(order):
    if used[start]:
        continue

    stack = [start]
    used[start] = True
    component_costs = []

    while stack:
        v = stack.pop()
        component_costs.append(cost[v])

        for u in reversed_graph[v]:
            if not used[u]:
                used[u] = True
                stack.append(u)

    minimum = min(component_costs)

    total += minimum

    ways = ways * component_costs.count(minimum) % MOD

print(total, ways)