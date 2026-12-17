"""
AZWORXSCIENCE Mission 07 — Concept 04: Linear Data Structures
Concept ID: computer-science.data-structures.linear
Version: 0.1.0 | License: NOASSERTION

Educational, deterministic Python 3 implementations of StaticArray, DynamicArray
(with exact write instrumentation), SinglyLinkedList, DoublyLinkedList,
ArrayStack, CircularArrayQueue, and LinkedDeque.
"""

from __future__ import annotations

from typing import Generic, List, Optional, TypeVar

T = TypeVar("T")
MAX_CAPACITY = 100_000


class StaticArray(Generic[T]):
    """Fixed-capacity contiguous sequence model with O(1) indexed access."""

    def __init__(self, capacity: int, fill_value: Optional[T] = None) -> None:
        if isinstance(capacity, bool) or not isinstance(capacity, int) or not (0 <= capacity <= MAX_CAPACITY):
            raise ValueError(f"capacity must be an integer in [0, {MAX_CAPACITY}].")
        self._capacity = capacity
        self._data: List[Optional[T]] = [fill_value] * capacity

    @property
    def capacity(self) -> int:
        return self._capacity

    def get(self, index: int) -> Optional[T]:
        if isinstance(index, bool) or not isinstance(index, int) or not (0 <= index < self._capacity):
            raise IndexError(f"StaticArray index {index} out of range [0, {self._capacity - 1}].")
        return self._data[index]

    def set(self, index: int, value: Optional[T]) -> None:
        if isinstance(index, bool) or not isinstance(index, int) or not (0 <= index < self._capacity):
            raise IndexError(f"StaticArray index {index} out of range [0, {self._capacity - 1}].")
        self._data[index] = value

    def to_list(self) -> List[Optional[T]]:
        return list(self._data)


class DynamicArray(Generic[T]):
    """Resizable array with doubling strategy (factor 2) and exact write counters."""

    def __init__(self, initial_capacity: int = 1) -> None:
        if (
            isinstance(initial_capacity, bool)
            or not isinstance(initial_capacity, int)
            or not (1 <= initial_capacity <= MAX_CAPACITY)
        ):
            raise ValueError(f"initial_capacity must be an integer in [1, {MAX_CAPACITY}].")
        self._capacity = initial_capacity
        self._size = 0
        self._buffer: List[Optional[T]] = [None] * initial_capacity
        self.resize_count = 0
        self.total_writes = 0

    def __len__(self) -> int:
        return self._size

    @property
    def capacity(self) -> int:
        return self._capacity

    def _resize(self, new_capacity: int) -> None:
        if new_capacity > MAX_CAPACITY or new_capacity <= self._capacity:
            raise MemoryError(f"DynamicArray capacity limit {MAX_CAPACITY} exceeded.")
        new_buf: List[Optional[T]] = [None] * new_capacity
        for i in range(self._size):
            new_buf[i] = self._buffer[i]
            self.total_writes += 1
        self._buffer = new_buf
        self._capacity = new_capacity
        self.resize_count += 1

    def get(self, index: int) -> T:
        if isinstance(index, bool) or not isinstance(index, int) or not (0 <= index < self._size):
            raise IndexError("DynamicArray index out of range.")
        return self._buffer[index]  # type: ignore[return-value]

    def set(self, index: int, value: T) -> None:
        if isinstance(index, bool) or not isinstance(index, int) or not (0 <= index < self._size):
            raise IndexError("DynamicArray index out of range.")
        self._buffer[index] = value
        self.total_writes += 1

    def append(self, value: T) -> None:
        if self._size == self._capacity:
            self._resize(min(MAX_CAPACITY, self._capacity * 2))
        self._buffer[self._size] = value
        self._size += 1
        self.total_writes += 1

    def insert(self, index: int, value: T) -> None:
        if isinstance(index, bool) or not isinstance(index, int) or not (0 <= index <= self._size):
            raise IndexError("DynamicArray insert index out of range.")
        if self._size == self._capacity:
            self._resize(min(MAX_CAPACITY, self._capacity * 2))
        for i in range(self._size, index, -1):
            self._buffer[i] = self._buffer[i - 1]
            self.total_writes += 1
        self._buffer[index] = value
        self._size += 1
        self.total_writes += 1

    def pop(self, index: Optional[int] = None) -> T:
        if self._size == 0:
            raise IndexError("Cannot pop from empty DynamicArray.")
        idx = self._size - 1 if index is None else index
        if isinstance(idx, bool) or not isinstance(idx, int) or not (0 <= idx < self._size):
            raise IndexError("DynamicArray pop index out of range.")
        val = self._buffer[idx]
        for i in range(idx, self._size - 1):
            self._buffer[i] = self._buffer[i + 1]
            self.total_writes += 1
        self._buffer[self._size - 1] = None
        self._size -= 1
        return val  # type: ignore[return-value]

    def to_list(self) -> List[T]:
        return [self._buffer[i] for i in range(self._size)]  # type: ignore[misc]


class _SinglyNode(Generic[T]):
    __slots__ = ("value", "next")

    def __init__(self, value: T, next_node: Optional[_SinglyNode[T]] = None) -> None:
        self.value = value
        self.next = next_node


class SinglyLinkedList(Generic[T]):
    """Singly linked list with head and tail pointers."""

    def __init__(self) -> None:
        self._head: Optional[_SinglyNode[T]] = None
        self._tail: Optional[_SinglyNode[T]] = None
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def prepend(self, value: T) -> None:
        if self._size >= MAX_CAPACITY:
            raise MemoryError("SinglyLinkedList capacity limit exceeded.")
        node = _SinglyNode(value, self._head)
        self._head = node
        if self._tail is None:
            self._tail = node
        self._size += 1

    def append(self, value: T) -> None:
        if self._size >= MAX_CAPACITY:
            raise MemoryError("SinglyLinkedList capacity limit exceeded.")
        node = _SinglyNode(value)
        if self._tail is None:
            self._head = self._tail = node
        else:
            self._tail.next = node
            self._tail = node
        self._size += 1

    def pop_front(self) -> T:
        if self._head is None:
            raise IndexError("Cannot pop_front from empty SinglyLinkedList.")
        val = self._head.value
        self._head = self._head.next
        if self._head is None:
            self._tail = None
        self._size -= 1
        return val

    def delete_first(self, value: T) -> bool:
        prev: Optional[_SinglyNode[T]] = None
        curr = self._head
        while curr is not None:
            if curr.value == value:
                if prev is None:
                    self._head = curr.next
                else:
                    prev.next = curr.next
                if curr is self._tail:
                    self._tail = prev
                self._size -= 1
                return True
            prev, curr = curr, curr.next
        return False

    def get(self, index: int) -> T:
        if isinstance(index, bool) or not isinstance(index, int) or not (0 <= index < self._size):
            raise IndexError("SinglyLinkedList index out of range.")
        curr = self._head
        for _ in range(index):
            assert curr is not None
            curr = curr.next
        assert curr is not None
        return curr.value

    def to_list(self) -> List[T]:
        out: List[T] = []
        curr = self._head
        while curr is not None:
            out.append(curr.value)
            curr = curr.next
        assert len(out) == self._size
        return out


class _DoublyNode(Generic[T]):
    __slots__ = ("value", "prev", "next")

    def __init__(
        self,
        value: T,
        prev_node: Optional[_DoublyNode[T]] = None,
        next_node: Optional[_DoublyNode[T]] = None,
    ) -> None:
        self.value = value
        self.prev = prev_node
        self.next = next_node


class DoublyLinkedList(Generic[T]):
    """Doubly linked list with head and tail pointers and structural invariant checker."""

    def __init__(self) -> None:
        self._head: Optional[_DoublyNode[T]] = None
        self._tail: Optional[_DoublyNode[T]] = None
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def prepend(self, value: T) -> None:
        if self._size >= MAX_CAPACITY:
            raise MemoryError("DoublyLinkedList capacity limit exceeded.")
        node = _DoublyNode(value, None, self._head)
        if self._head is not None:
            self._head.prev = node
        else:
            self._tail = node
        self._head = node
        self._size += 1

    def append(self, value: T) -> None:
        if self._size >= MAX_CAPACITY:
            raise MemoryError("DoublyLinkedList capacity limit exceeded.")
        node = _DoublyNode(value, self._tail, None)
        if self._tail is not None:
            self._tail.next = node
        else:
            self._head = node
        self._tail = node
        self._size += 1

    def pop_front(self) -> T:
        if self._head is None:
            raise IndexError("Cannot pop_front from empty DoublyLinkedList.")
        val = self._head.value
        self._head = self._head.next
        if self._head is not None:
            self._head.prev = None
        else:
            self._tail = None
        self._size -= 1
        return val

    def pop_back(self) -> T:
        if self._tail is None:
            raise IndexError("Cannot pop_back from empty DoublyLinkedList.")
        val = self._tail.value
        self._tail = self._tail.prev
        if self._tail is not None:
            self._tail.next = None
        else:
            self._head = None
        self._size -= 1
        return val

    def check_invariants(self) -> bool:
        if self._size == 0:
            return self._head is None and self._tail is None
        assert self._head is not None and self._tail is not None
        if self._head.prev is not None or self._tail.next is not None:
            return False
        fwd: List[T] = []
        curr = self._head
        while curr is not None:
            if curr.next is not None and curr.next.prev is not curr:
                return False
            fwd.append(curr.value)
            curr = curr.next
        bwd: List[T] = []
        curr = self._tail
        while curr is not None:
            bwd.append(curr.value)
            curr = curr.prev
        return len(fwd) == self._size and fwd == list(reversed(bwd))

    def to_list(self) -> List[T]:
        out: List[T] = []
        curr = self._head
        while curr is not None:
            out.append(curr.value)
            curr = curr.next
        return out


class ArrayStack(Generic[T]):
    """LIFO Stack ADT backed by DynamicArray."""

    def __init__(self) -> None:
        self._storage: DynamicArray[T] = DynamicArray()

    def __len__(self) -> int:
        return len(self._storage)

    def is_empty(self) -> bool:
        return len(self._storage) == 0

    def push(self, value: T) -> None:
        self._storage.append(value)

    def pop(self) -> T:
        if self.is_empty():
            raise IndexError("Stack underflow: cannot pop from empty stack.")
        return self._storage.pop()

    def peek(self) -> T:
        if self.is_empty():
            raise IndexError("Cannot peek empty stack.")
        return self._storage.get(len(self._storage) - 1)


class CircularArrayQueue(Generic[T]):
    """FIFO Queue ADT backed by a resizable circular array."""

    def __init__(self, initial_capacity: int = 4) -> None:
        if (
            isinstance(initial_capacity, bool)
            or not isinstance(initial_capacity, int)
            or not (1 <= initial_capacity <= MAX_CAPACITY)
        ):
            raise ValueError(f"initial_capacity must be in [1, {MAX_CAPACITY}].")
        self._buf: List[Optional[T]] = [None] * initial_capacity
        self._head = 0
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def is_empty(self) -> bool:
        return self._size == 0

    def _grow(self) -> None:
        new_cap = min(MAX_CAPACITY, len(self._buf) * 2)
        if new_cap == len(self._buf):
            raise MemoryError("CircularArrayQueue capacity limit exceeded.")
        new_buf: List[Optional[T]] = [None] * new_cap
        for i in range(self._size):
            new_buf[i] = self._buf[(self._head + i) % len(self._buf)]
        self._buf = new_buf
        self._head = 0

    def enqueue(self, value: T) -> None:
        if self._size == len(self._buf):
            self._grow()
        tail_idx = (self._head + self._size) % len(self._buf)
        self._buf[tail_idx] = value
        self._size += 1

    def dequeue(self) -> T:
        if self._size == 0:
            raise IndexError("Queue underflow: cannot dequeue from empty queue.")
        val = self._buf[self._head]
        self._buf[self._head] = None
        self._head = (self._head + 1) % len(self._buf)
        self._size -= 1
        return val  # type: ignore[return-value]

    def front(self) -> T:
        if self._size == 0:
            raise IndexError("Cannot inspect front of empty queue.")
        return self._buf[self._head]  # type: ignore[return-value]


class LinkedDeque(Generic[T]):
    """Double-ended queue ADT backed by DoublyLinkedList."""

    def __init__(self) -> None:
        self._dll: DoublyLinkedList[T] = DoublyLinkedList()

    def __len__(self) -> int:
        return len(self._dll)

    def append_left(self, value: T) -> None:
        self._dll.prepend(value)

    def append_right(self, value: T) -> None:
        self._dll.append(value)

    def pop_left(self) -> T:
        return self._dll.pop_front()

    def pop_right(self) -> T:
        return self._dll.pop_back()

    def to_list(self) -> List[T]:
        return self._dll.to_list()


if __name__ == "__main__":
    da: DynamicArray[int] = DynamicArray(1)
    for i in range(1000):
        da.append(i)
    print(f"DynamicArray n=1000: cap={da.capacity}, resizes={da.resize_count}, writes={da.total_writes}")
