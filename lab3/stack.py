class Stack:
    class StackError(ValueError):
        pass

    class Node:
        def __init__(self, value: int, next=None):
            self.value = value
            self.next = next
            self.min_here = value if next is None else min(value, next.min_here)

    def __init__(self):
        self.top = None
        self.len = 0

    def is_empty(self) -> bool:
        return self.top is None and self.len == 0

    def pop(self) -> int:
        if self.is_empty():
            raise self.StackError("Unable to pop, the stack is empty")
        top_value = self.top.value
        self.len -= 1
        self.top = self.top.next
        return top_value

    def push(self, x: int) -> None:
        new_node = self.Node(value=x, next=self.top)
        self.top = new_node
        self.len += 1

    def peek(self) -> int:
        if self.is_empty():
            raise self.StackError("Unable to peek, the stack is empty")
        else:
            return self.top.value

    def __len__(self) -> int:
        return self.len

    def min(self) -> int:
        return self.top.min_here
