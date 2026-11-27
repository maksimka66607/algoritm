"""LRU-кэш на хэш-таблице и двусвязном списке."""

from structures.hash_table import HashTable


class _Node:
    def __init__(self, key=None, value=None):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCache:
    def __init__(self, capacity):
        if type(capacity) is not int or capacity < 0:
            raise ValueError("Ёмкость должна быть целым неотрицательным числом")

        self._capacity = capacity
        self._nodes = HashTable()
        self._head = _Node()
        self._tail = _Node()
        self._head.next = self._tail
        self._tail.prev = self._head

    def __len__(self):
        return len(self._nodes)

    def _unlink(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def _append_recent(self, node):
        node.prev = self._tail.prev
        node.next = self._tail
        node.prev.next = node
        self._tail.prev = node

    def get(self, key, default=None):
        node = self._nodes.get(key)
        if node is None:
            return default
        self._unlink(node)
        self._append_recent(node)
        return node.value

    def put(self, key, value):
        if self._capacity == 0:
            return
        node = self._nodes.get(key)
        if node is None:
            node = _Node(key, value)
            self._nodes[key] = node
        else:
            node.value = value
            self._unlink(node)
        self._append_recent(node)

        if len(self._nodes) > self._capacity:
            oldest = self._head.next
            del self._nodes[oldest.key]
            self._unlink(oldest)
