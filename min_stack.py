class MinStack:
    def __init__(self):
        self._items = []
        self._mins = [float("inf")]   # sentinel: минимум пустого стека

    def push(self, item):
        self._items.append(item)
        self._mins.append(min(item, self._mins[-1]))

    def pop(self):
        if not self._items:
            raise IndexError("pop from empty stack")
        self._mins.pop()
        return self._items.pop()

    def peek(self):
        if not self._items:
            raise IndexError("peek from empty stack")
        return self._items[-1]

    def get_min(self):
        if not self._items:
            raise IndexError("get_min from empty stack")
        return self._mins[-1]

    def __len__(self):
        return len(self._items)
