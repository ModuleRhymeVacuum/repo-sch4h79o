"""Tests for datastructs.queue module."""

import pytest

from src.datastructs.queue import Queue


class TestQueue:
    def test_enqueue_dequeue(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        assert q.dequeue() == 1
        assert q.dequeue() == 2

    def test_front(self):
        q = Queue()
        q.enqueue("a")
        q.enqueue("b")
        assert q.front() == "a"

    def test_dequeue_empty_raises(self):
        q = Queue()
        with pytest.raises(IndexError):
            q.dequeue()

    def test_front_empty_raises(self):
        q = Queue()
        with pytest.raises(IndexError):
            q.front()

    def test_is_empty(self):
        q = Queue()
        assert q.is_empty()
        q.enqueue(1)
        assert not q.is_empty()

    def test_size(self):
        q = Queue()
        assert q.size() == 0
        q.enqueue(1)
        q.enqueue(2)
        assert q.size() == 2

    def test_clear(self):
        q = Queue()
        q.enqueue(1)
        q.clear()
        assert q.is_empty()

    def test_len(self):
        q = Queue()
        q.enqueue(1)
        assert len(q) == 1

    def test_contains(self):
        q = Queue()
        q.enqueue(42)
        assert 42 in q
        assert 99 not in q

    def test_repr(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        assert repr(q) == "Queue([1, 2])"
