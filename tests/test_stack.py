"""Tests for datastructs.stack module."""

import pytest

from src.datastructs.stack import Stack


class TestStack:
    def test_push_and_pop(self):
        s = Stack()
        s.push(1)
        s.push(2)
        assert s.pop() == 2

    def test_peek(self):
        s = Stack()
        s.push(42)
        assert s.peek() == 42

    def test_is_empty(self):
        s = Stack()
        assert s.is_empty()
        s.push(1)
        assert not s.is_empty()

    def test_pop_empty(self):
        s = Stack()
        with pytest.raises(IndexError):
            s.pop()

    def test_peek_empty(self):
        s = Stack()
        with pytest.raises(IndexError):
            s.peek()

    def test_size(self):
        s = Stack()
        assert s.size() == 0
        s.push(1)
        assert s.size() == 1

    def test_clear(self):
        s = Stack()
        s.push(1)
        s.clear()
        assert s.is_empty()

    def test_len(self):
        s = Stack()
        s.push(1)
        assert len(s) == 1

    def test_contains(self):
        s = Stack()
        s.push(42)
        assert 42 in s
        assert 99 not in s

    def test_repr(self):
        s = Stack()
        s.push(1)
        assert repr(s) == "Stack([1])"
