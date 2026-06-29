"""Singly linked list implementation."""


class Node:
    """A node in a singly linked list."""

    def __init__(self, data, next_node=None):
        self.data = data
        self.next = next_node


class LinkedList:
    """A singly linked list."""

    def __init__(self):
        self._head = None
        self._size = 0

    def append(self, data):
        """Add an element to the end of the list."""
        new_node = Node(data)
        if self._head is None:
            self._head = new_node
        else:
            current = self._head
            while current.next is not None:
                current = current.next
            current.next = new_node
        self._size += 1

    def prepend(self, data):
        """Add an element to the beginning of the list."""
        new_node = Node(data, self._head)
        self._head = new_node
        self._size += 1

    def delete(self, data):
        """Delete the first occurrence of data.

        Raises:
            ValueError: If data is not found.
        """
        if self._head is None:
            raise ValueError(f"{data} not found in list")

        if self._head.data == data:
            self._head = self._head.next
            self._size -= 1
            return

        current = self._head
        while current.next is not None:
            if current.next.data == data:
                current.next = current.next.next
                self._size -= 1
                return
            current = current.next

        raise ValueError(f"{data} not found in list")

    def find(self, data):
        """Return True if data exists in the list."""
        current = self._head
        while current is not None:
            if current.data == data:
                return True
            current = current.next
        return False

    def to_list(self):
        """Return the linked list as a Python list."""
        result = []
        current = self._head
        while current is not None:
            result.append(current.data)
            current = current.next
        return result

    def reverse(self):
        """Reverse the linked list in place."""
        prev = None
        current = self._head
        while current is not None:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self._head = prev

    def is_empty(self):
        """Return True if the list is empty."""
        return self._head is None

    def size(self):
        """Return the number of elements in the list."""
        return self._size

    def __repr__(self):
        return f"LinkedList({self.to_list()!r})"

    def __len__(self):
        return self._size

    def __contains__(self, data):
        return self.find(data)
