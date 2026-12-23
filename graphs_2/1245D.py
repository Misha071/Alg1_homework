n = int(input())

points = [(0, 0)] + [
    tuple(map(int, input().split()))
    for _ in range(n)
]

c = [0] + list(map(int, input().split()))
k = [0] + list(map(int, input().split()))

dist = c.copy()
parent = [0] * (n + 1)
used = [False] * (n + 1)

total = 0
stations = []
connections = []

for _ in range(n):
    v = -1

    # Ищем вершину с минимальной стоимостью подключения
    for i in range(1, n + 1):
        if not used[i] and (v == -1 or dist[i] < dist[v]):
            v = i

    used[v] = True
    total += dist[v]

    # Строим электростанцию или прокладываем кабель
    if parent[v] == 0:
        stations.append(v)
    else:
        connections.append((parent[v], v))

    # Обновляем стоимость подключения остальных городов
    x, y = points[v]

    for i in range(1, n + 1):
        if not used[i]:
            xi, yi = points[i]

            cost = (abs(x - xi) + abs(y - yi)) * (k[v] + k[i])

            if cost < dist[i]:
                dist[i] = cost
                parent[i] = v

print(total)
print(len(stations))
print(*stations)
print(len(connections))

for u, v in connections:
    print(u, v)