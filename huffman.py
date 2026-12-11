import heapq
from collections import Counter


class _Node:
    __slots__ = ("freq", "char", "left", "right")

    def __init__(self, freq, char=None, left=None, right=None):
        self.freq = freq
        self.char = char
        self.left = left
        self.right = right


def huffman_codes(text):
    if not text:
        return {}
    counts = Counter(text)
    # (частота, порядковый номер, узел): номер нужен, чтобы heapq
    # никогда не сравнивал сами узлы
    heap = [(freq, i, _Node(freq, char))
            for i, (char, freq) in enumerate(sorted(counts.items()))]
    heapq.heapify(heap)
    serial = len(heap)
    while len(heap) > 1:
        f1, _, n1 = heapq.heappop(heap)
        f2, _, n2 = heapq.heappop(heap)
        heapq.heappush(heap, (f1 + f2, serial, _Node(f1 + f2, None, n1, n2)))
        serial += 1
    root = heap[0][2]
    if root.char is not None:                 # единственная уникальная буква
        return {root.char: "0"}
    codes = {}
    stack = [(root, "")]
    while stack:
        node, code = stack.pop()
        if node.char is not None:
            codes[node.char] = code
        else:
            stack.append((node.left, code + "0"))
            stack.append((node.right, code + "1"))
    return codes
