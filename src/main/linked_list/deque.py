from linked_list.node import DoublyNode, make_sentinel_pair


class Deque:

    def __init__(self):
        self._head, self._tail = make_sentinel_pair()

    def is_empty(self) -> bool:
        return self._head.next == self._tail

    def append(self, value: int) -> None:
        prev, node, next = self._tail.prev, DoublyNode(val=value), self._tail
        prev.next = node
        next.prev = node
        node.prev = prev
        node.next = next

    def appendleft(self, value: int) -> None:
        prev, node, next = self._head, DoublyNode(val=value), self._head.next
        prev.next = node
        next.prev = node
        node.prev = prev
        node.next = next

    def pop(self) -> int:
        if self.is_empty():
            return -1
        prev, next = self._tail.prev.prev, self._tail
        popped_val = self._tail.prev.val
        self._tail.prev = prev
        prev.next = next
        return popped_val

    def popleft(self) -> int:
        if self.is_empty():
            return -1
        prev, next = self._head, self._head.next.next
        popped_val = self._head.next.val
        prev.next = next
        next.prev = prev
        return popped_val

    def __iter__(self):
        ptr = self._head.next
        while ptr != self._tail:
            yield ptr.val
            ptr = ptr.next
