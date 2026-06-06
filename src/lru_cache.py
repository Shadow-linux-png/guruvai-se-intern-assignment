from typing import Optional


class Node:
    """Represents a node in the doubly linked list."""

    def __init__(self, key: int, value: int):
        self.key = key
        self.value = value
        self.prev: Optional["Node"] = None
        self.next: Optional["Node"] = None


class LRUCache:
    """
    Least Recently Used (LRU) Cache.

    Supports:
    - get(key) -> O(1)
    - put(key, value) -> O(1)

    Uses:
    - Hash Map for O(1) lookup
    - Doubly Linked List for O(1) insertion/deletion
    """

    def __init__(self, capacity: int):
        if capacity <= 0:
            raise ValueError("Capacity must be greater than 0")

        self.capacity = capacity
        self.cache = {}

        # Dummy head and tail nodes
        self.head = Node(0, 0)
        self.tail = Node(0, 0)

        self.head.next = self.tail
        self.tail.prev = self.head

    def _add_to_head(self, node: Node) -> None:
        """
        Add node right after head.
        Most recently used position.
        """
        node.prev = self.head
        node.next = self.head.next

        self.head.next.prev = node
        self.head.next = node

    def _remove_node(self, node: Node) -> None:
        """Remove node from doubly linked list."""
        prev_node = node.prev
        next_node = node.next

        prev_node.next = next_node
        next_node.prev = prev_node

    def _move_to_head(self, node: Node) -> None:
        """
        Move an existing node to the front.
        Marks it as recently used.
        """
        self._remove_node(node)
        self._add_to_head(node)

    def _pop_tail(self) -> Node:
        """
        Remove and return the least recently used node.
        """
        lru_node = self.tail.prev
        self._remove_node(lru_node)
        return lru_node

    def get(self, key: int) -> int:
        """
        Retrieve value by key.

        Returns:
            value if key exists
            -1 otherwise
        """
        if key not in self.cache:
            return -1

        node = self.cache[key]

        # Mark as recently used
        self._move_to_head(node)

        return node.value

    def put(self, key: int, value: int) -> None:
        """
        Insert or update key-value pair.

        If cache exceeds capacity,
        remove least recently used item.
        """

        if key in self.cache:
            node = self.cache[key]

            node.value = value

            # Mark as recently used
            self._move_to_head(node)

        else:
            new_node = Node(key, value)

            self.cache[key] = new_node

            self._add_to_head(new_node)

            if len(self.cache) > self.capacity:
                lru_node = self._pop_tail()

                del self.cache[lru_node.key]


if __name__ == "__main__":
    cache = LRUCache(2)

    cache.put(1, 100)
    cache.put(2, 200)

    print(cache.get(1))  # 100

    cache.put(3, 300)

    print(cache.get(2))  # -1

    cache.put(4, 400)

    print(cache.get(1))  # -1
    print(cache.get(3))  # 300
    print(cache.get(4))  # 400