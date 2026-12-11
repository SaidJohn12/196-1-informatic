class PriorityQueue:
    def __init__(self):
        self._items = []              # отсортирован: самый срочный в конце
        self._next_serial = 0

    def is_empty(self):
        return not self._items

    def __len__(self):
        return len(self._items)

    def push(self, item, priority):
        # новичок встаёт за всеми элементами с тем же приоритетом
        i = 0
        while i < len(self._items) and self._items[i][0] <= priority:
            i += 1
        self._items.insert(i, (priority, self._next_serial, item))
        self._next_serial += 1

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty priority queue")
        return self._items.pop()[2]

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty priority queue")
        return self._items[-1][2]


def merge_k_sorted(lists):
    queue = PriorityQueue()
    for li, lst in enumerate(lists):
        if lst:                       # пустые списки просто не попадают в очередь
            queue.push((li, 0), lst[0])
    result = []
    while not queue.is_empty():
        li, pos = queue.pop()
        result.append(lists[li][pos])
        nxt = pos + 1
        if nxt < len(lists[li]):
            queue.push((li, nxt), lists[li][nxt])
    return result
