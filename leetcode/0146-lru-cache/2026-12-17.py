"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/lru-cache/
Pattern: Design / Hash Map + Doubly Linked List
Time: O(1) per get/put, Space: O(capacity)
"""


class _Node:
    __slots__ = ("key", "val", "prev", "next")

    def __init__(self, key: int = 0, val: int = 0) -> None:
        self.key = key
        self.val = val
        self.prev: "_Node | None" = None
        self.next: "_Node | None" = None


class LRUCache:
    def __init__(self, capacity: int) -> None:
        self.capacity = capacity
        self.cache: dict[int, _Node] = {}
        # Sentinel head (most recently used) and tail (least recently used)
        self.head = _Node()
        self.tail = _Node()
        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node: _Node) -> None:
        prev_node, next_node = node.prev, node.next
        assert prev_node is not None and next_node is not None
        prev_node.next = next_node
        next_node.prev = prev_node

    def _insert_front(self, node: _Node) -> None:
        # Place node right after sentinel head (most recent position)
        first = self.head.next
        assert first is not None
        node.prev = self.head
        node.next = first
        self.head.next = node
        first.prev = node

    def get(self, key: int) -> int:
        node = self.cache.get(key)
        if node is None:
            return -1
        # Refresh recency by moving to the front
        self._remove(node)
        self._insert_front(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        node = self.cache.get(key)
        if node is not None:
            node.val = value
            self._remove(node)
            self._insert_front(node)
            return

        new_node = _Node(key, value)
        self.cache[key] = new_node
        self._insert_front(new_node)

        if len(self.cache) > self.capacity:
            # Evict the least recently used node right before sentinel tail
            lru = self.tail.prev
            assert lru is not None and lru is not self.head
            self._remove(lru)
            del self.cache[lru.key]
