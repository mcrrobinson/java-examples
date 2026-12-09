from typing import Any

class Stack:
    def __init__(self, element:list) -> None:
        self.stack = element

    def push(self, element: Any) -> None:
        self.stack.append(element)

    def pop(self) -> None:
        if len(self.stack) != 0:
            del(self.stack[-1])

    def peek(self) -> Any:
        pass

    def length(self) -> int:
        return len(self.stack)

    def to_list(self) -> list:
        return self.stack

stack = Stack([1,2,3,4,5])

print(stack.to_list())
stack.pop()
print(stack.to_list())
stack.push(5)
print(stack.to_list())