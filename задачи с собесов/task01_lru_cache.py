class _Node:
    def __init__(self, key: int = 0, value: int = 0):
        self.key = key
        self.value = value
        self.prev = self
        self.next = self


class LRUCache:
    def __init__(self, capacity: int):
        if capacity < 0:
            raise ValueError("Ёмкость должна быть неотрицательной")
        self.capacity = capacity
        self._nodes: dict[int, _Node] = {}
        self._root = _Node()

    @staticmethod
    def _unlink(node: _Node) -> None:
        node.prev.next = node.next
        node.next.prev = node.prev

    def _append(self, node: _Node) -> None:
        last = self._root.prev
        node.prev = last
        node.next = self._root
        last.next = node
        self._root.prev = node

    def get(self, key: int) -> int:
        node = self._nodes.get(key)
        if node is None:
            return -1
        self._unlink(node)
        self._append(node)
        return node.value

    def put(self, key: int, value: int) -> None:
        if self.capacity == 0:
            return
        node = self._nodes.get(key)
        if node is not None:
            self._unlink(node)
            node.value = value
        else:
            if len(self._nodes) == self.capacity:
                oldest = self._root.next
                self._unlink(oldest)
                del self._nodes[oldest.key]
            node = _Node(key, value)
            self._nodes[key] = node
        self._append(node)
