class Node:
    def __init__(self, point, parent):
        self.x, self.y = point

        self.left = None
        self.right = None
        self.parent = parent

        self.active = 0
        self.count = 0

        self.xmin = self.xmax = self.x
        self.ymin = self.ymax = self.y


nodes = {}


def build(points, depth=0, parent=None):
    if not points:
        return None

    axis = depth % 2

    points.sort(key=lambda p: p[axis])

    mid = len(points) // 2

    node = Node(points[mid], parent)
    nodes[points[mid]] = node

    node.left = build(points[:mid], depth + 1, node)
    node.right = build(points[mid + 1:], depth + 1, node)

    for child in (node.left, node.right):
        if child is not None:
            node.xmin = min(node.xmin, child.xmin)
            node.xmax = max(node.xmax, child.xmax)

            node.ymin = min(node.ymin, child.ymin)
            node.ymax = max(node.ymax, child.ymax)

    return node


def update(point, delta):
    node = nodes[point]

    node.active += delta

    while node is not None:
        node.count += delta
        node = node.parent


def query(node, la, ra, lb, rb):
    if node is None or node.count == 0:
        return 0

    if node.xmax < la or node.xmin > ra:
        return 0

    if node.ymax < lb or node.ymin > rb:
        return 0

    if (la <= node.xmin and node.xmax <= ra
            and lb <= node.ymin and node.ymax <= rb):
        return node.count

    result = 0

    if la <= node.x <= ra and lb <= node.y <= rb:
        result = node.active

    result += query(node.left, la, ra, lb, rb)
    result += query(node.right, la, ra, lb, rb)

    return result


n, m = map(int, input().split())

a = list(map(int, input().split()))
b = list(map(int, input().split()))

queries = []

for _ in range(m):
    queries.append(list(map(int, input().split())))

pos = [0] * (n + 1)

for i in range(n):
    pos[a[i]] = i + 1

b = [0] + [pos[x] for x in b]

cur = b.copy()

points = set()

for i in range(1, n + 1):
    points.add((cur[i], i))

for q in queries:
    if q[0] == 2:
        _, i, j = q

        cur[i], cur[j] = cur[j], cur[i]

        points.add((cur[i], i))
        points.add((cur[j], j))

root = build(list(points))

for i in range(1, n + 1):
    update((b[i], i), 1)

for q in queries:
    if q[0] == 1:
        _, la, ra, lb, rb = q

        print(query(root, la, ra, lb, rb))

    else:
        _, i, j = q

        if i == j:
            continue

        update((b[i], i), -1)
        update((b[j], j), -1)

        b[i], b[j] = b[j], b[i]

        update((b[i], i), 1)
        update((b[j], j), 1)