"""Tests for datastructs.linked_list module."""

import pytest

from src.datastructs.linked_list import LinkedList


class TestLinkedList:
    def test_append(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.to_list() == [1, 2, 3]

    def test_prepend(self):
        ll = LinkedList()
        ll.prepend(1)
        ll.prepend(2)
        assert ll.to_list() == [2, 1]

    def test_delete_head(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.delete(1)
        assert ll.to_list() == [2]

    def test_delete_middle(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        ll.delete(2)
        assert ll.to_list() == [1, 3]

    def test_delete_tail(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        ll.delete(3)
        assert ll.to_list() == [1, 2]

    def test_delete_not_found(self):
        ll = LinkedList()
        ll.append(1)
        with pytest.raises(ValueError, match="not found"):
            ll.delete(99)

    def test_delete_from_empty(self):
        ll = LinkedList()
        with pytest.raises(ValueError, match="not found"):
            ll.delete(1)

    def test_find(self):
        ll = LinkedList()
        ll.append(10)
        ll.append(20)
        assert ll.find(10) is True
        assert ll.find(99) is False

    def test_reverse(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        ll.reverse()
        assert ll.to_list() == [3, 2, 1]

    def test_reverse_empty(self):
        ll = LinkedList()
        ll.reverse()
        assert ll.to_list() == []

    def test_is_empty(self):
        ll = LinkedList()
        assert ll.is_empty() is True
        ll.append(1)
        assert ll.is_empty() is False

    def test_size(self):
        ll = LinkedList()
        assert ll.size() == 0
        ll.append(1)
        ll.append(2)
        assert ll.size() == 2

    def test_len(self):
        ll = LinkedList()
        ll.append(1)
        assert len(ll) == 1

    def test_contains(self):
        ll = LinkedList()
        ll.append(5)
        assert 5 in ll
        assert 99 not in ll

    def test_repr(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        assert repr(ll) == "LinkedList([1, 2])"
