class Deque:
    def __init__(self):
        self._data = [None] * 4
        self._head = 0     # ячейка первого элемента
        self._size = 0

    @property
    def capacity(self):
        return len(self._data)

    def is_empty(self):
        return self._size == 0

    def _index(self, offset):
        return (self._head + offset) % len(self._data)

    def _grow(self):
        bigger = [None] * (2 * len(self._data))
        for i in range(self._size):
            bigger[i] = self._data[self._index(i)]
        self._data = bigger
        self._head = 0

    def push_back(self, item):
        if self._size == len(self._data):
            self._grow()
        self._data[self._index(self._size)] = item   # ячейка за концом
        self._size += 1

    def push_front(self, item):
        if self._size == len(self._data):
            self._grow()
        self._head = (self._head - 1) % len(self._data)   # по кругу назад
        self._data[self._head] = item
        self._size += 1

    def _pop_from(self, offset, forward):
        if self._size == 0:
            raise IndexError("pop from empty deque")
        i = self._index(offset)
        item = self._data[i]
        self._data[i] = None
        self._size -= 1
        if forward:                      # pop_front: head сдвигается вперёд
            self._head = self._index(1) if self._size else 0
        return item

    def pop_front(self):
        return self._pop_from(0, forward=True)

    def pop_back(self):
        if self._size == 0:
            raise IndexError("pop from empty deque")
        i = self._index(self._size - 1)  # последняя занятая ячейка
        item = self._data[i]
        self._data[i] = None
        self._size -= 1
        return item

    def front(self):
        if self._size == 0:
            raise IndexError("front from empty deque")
        return self._data[self._head]

    def back(self):
        if self._size == 0:
            raise IndexError("back from empty deque")
        return self._data[self._index(self._size - 1)]

    def __len__(self):
        return self._size
