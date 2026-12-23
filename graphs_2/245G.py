from collections import defaultdict, Counter

m = int(input())

graph = defaultdict(list)

for _ in range(m):
    a, b = input().split()

    graph[a].append(b)
    graph[b].append(a)

n = len(graph)

print(n)

for user, friends in graph.items():

    # Оптимизация для пользователей с одним другом
    if len(friends) == 1:
        friend = friends[0]
        count = len(graph[friend]) - 1

        if count == 0:
            count = n - 2

        print(user, count)
        continue

    scores = Counter()

    # Перебираем друзей друзей
    for friend in friends:
        scores.update(graph[friend])

    # Исключаем самого пользователя
    scores.pop(user, None)

    # Исключаем существующих друзей
    for friend in friends:
        scores.pop(friend, None)

    if scores:
        values = list(scores.values())

        maximum = max(values)
        count = values.count(maximum)
    else:
        count = n - 1 - len(friends)

    print(user, count)