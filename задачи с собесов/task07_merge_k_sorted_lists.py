from heapq import heapify, heappop, heappush
from typing import Optional


class ListNode:
    def __init__(self, val: int = 0, next: Optional["ListNode"] = None):
        self.val = val
        self.next = next


class Solution:
    def mergeKLists(self, lists: list[Optional[ListNode]]) -> Optional[ListNode]:
        # Индекс списка разрешает равенство значений без сравнения самих узлов.
        heap = [(node.val, i, node) for i, node in enumerate(lists) if node is not None]
        heapify(heap)
        dummy = tail = ListNode()
        while heap:
            _, i, node = heappop(heap)
            if node.next is not None:
                heappush(heap, (node.next.val, i, node.next))
            tail.next = node
            tail = node
        return dummy.next


def from_values(values: list[int]) -> Optional[ListNode]:
    head = None
    for value in reversed(values):
        head = ListNode(value, head)
    return head


def to_values(head: Optional[ListNode]) -> list[int]:
    values = []
    while head is not None:
        values.append(head.val)
        head = head.next
    return values
