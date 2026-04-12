from linked_list.deque import Deque


class TestDoublyLinkedList:
    def setup_method(self):
        self.de = Deque()

    def test_appendleft(self):
        self.de.appendleft(1)
        self.de.appendleft(2)
        self.de.appendleft(3)
        assert list(self.de) == [3, 2, 1]

    def test_append(self):
        self.de.append(1)
        self.de.append(2)
        self.de.append(3)
        assert list(self.de) == [1, 2, 3]

    def test_pop(self):
        assert self.de.pop() == -1
        self.de.append(1)
        self.de.append(2)
        assert self.de.pop() == 2
        assert self.de.pop() == 1
        assert self.de.pop() == -1

    def test_popleft(self):
        assert self.de.popleft() == -1
        self.de.append(1)
        self.de.append(2)
        assert self.de.popleft() == 1
        assert self.de.popleft() == 2
        assert self.de.popleft() == -1

    def test_is_empty(self):
        assert self.de.is_empty()

        self.de.appendleft(1)
        assert not self.de.is_empty()
        
        self.de.pop()
        assert self.de.is_empty()