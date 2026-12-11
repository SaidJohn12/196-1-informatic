class Node:
    def __init__(self, data, next=None, prev=None):
        self.data = data
        self.next = next
        self.prev = prev


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, data):
        node = Node(data, prev=self.tail)
        if self.tail is None:          # список пуст
            self.head = node
        else:
            self.tail.next = node
        self.tail = node

    def prepend(self, data):
        node = Node(data, next=self.head)
        if self.head is None:          # список пуст
            self.tail = node
        else:
            self.head.prev = node
        self.head = node

    def _unlink(self, node):
        if node.prev is None:
            self.head = node.next      # узел был головой
        else:
            node.prev.next = node.next
        if node.next is None:
            self.tail = node.prev      # узел был хвостом
        else:
            node.next.prev = node.prev

    def delete(self, data):
        node = self.head
        while node is not None and node.data != data:
            node = node.next
        if node is not None:
            self._unlink(node)

    def to_list(self):
        result = []
        node = self.head
        while node is not None:
            result.append(node.data)
            node = node.next
        return result

    def to_list_reverse(self):
        result = []
        node = self.tail
        while node is not None:
            result.append(node.data)
            node = node.prev
        return result
