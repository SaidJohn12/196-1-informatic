class DynamicArray:
    def __init__(self):
        self._data = [None] * 4
        self._size = 0

    @property
    def capacity(self):
        return len(self._data)

    def _check_index(self, i):
        if not isinstance(i, int) or isinstance(i, bool) or not (0 <= i < self._size):
            raise IndexError("index out of range")

    def append(self, item):
        if self._size == len(self._data):
            self._grow()
        self._data[self._size] = item
        self._size += 1

    def _grow(self):
        bigger = [None] * (2 * len(self._data))
        for i in range(self._size):
            bigger[i] = self._data[i]
        self._data = bigger

    def pop(self):
        if self._size == 0:
            raise IndexError("pop from empty array")
        self._size -= 1
        item = self._data[self._size]
        self._data[self._size] = None   # затираем ссылку на ушедший элемент
        return item

    def __getitem__(self, i):
        self._check_index(i)
        return self._data[i]

    def __setitem__(self, i, value):
        self._check_index(i)
        self._data[i] = value

    def __len__(self):
        return self._size
