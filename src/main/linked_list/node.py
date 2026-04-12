class SinglyNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

    @staticmethod
    def insert_multiple(vals):
        head = ptr = SinglyNode()
        for val in vals:
            while ptr.next:
                ptr = ptr.next
            ptr.next = SinglyNode(val)
        return head.next

    def __repr__(self):
        return f"{self.val} > {self.next}"

    def __iter__(self):
        ptr = self
        while ptr:
            yield ptr.val
            ptr = ptr.next


# Backwards-compatible alias
Node = SinglyNode


class DoublyNode:
    def __init__(self, prev=None, val=-1, next=None):
        self.prev = prev
        self.val = val
        self.next = next


def make_sentinel_pair():
    head, tail = DoublyNode(), DoublyNode()
    head.next = tail
    tail.prev = head
    return head, tail
