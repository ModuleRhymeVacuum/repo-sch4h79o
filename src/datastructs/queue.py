"""Queue data structure implementation."""

from collections import deque


class Queue:
    """A FIFO queue backed by a deque."""

    def __init__(self):
        self._items = deque()

    def enqueue(self, item):
        """Add an item to the back of the queue."""
        self._items.append(item)

    def dequeue(self):
        """Remove and return the front item.

        Raises:
            IndexError: If the queue is empty.
        """
        if self.is_empty():
            raise IndexError("Dequeue from empty queue")
        return self._items.popleft()

    def front(self):
        """Return the front item without removing it.

        Raises:
            IndexError: If the queue is empty.
        """
        if self.is_empty():
            raise IndexError("Front of empty queue")
        return self._items[0]

    def is_empty(self):
        """Return True if the queue is empty."""
        return len(self._items) == 0

    def size(self):
        """Return the number of items in the queue."""
        return len(self._items)

    def clear(self):
        """Remove all items from the queue."""
        self._items.clear()

    def __repr__(self):
        return f"Queue({list(self._items)!r})"

    def __len__(self):
        return len(self._items)

    def __contains__(self, item):
        return item in self._items
