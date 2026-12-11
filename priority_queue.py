class PriorityQueue:
    def __init__(self):
        self._items = []          # [(приоритет, номер, элемент)], самый срочный в конце

    def is_empty(self):
        return not self._items

    def __len__(self):
        return len(self._items)

    def push(self, item, priority):
        # счётчик номеров удерживает порядок прихода: равный приоритет
        # означает "позже", а сравнивать сами элементы не нужно никогда
        serial = self._next_serial
        self._next_serial += 1
        pair = (priority, serial, item)
        # вставка как в сортировке вставками: за всеми с тем же приоритетом
        i = len(self._items)
        while i > 0 and self._items[i - 1][0] > priority:
            i -= 1
        self._items.insert(i, pair)
