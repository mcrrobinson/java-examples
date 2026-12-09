from typing import Any

class Queue:
    def __init__(self, arr:list) -> None:
        self.queue = arr

    def enqueue(self,element:Any) -> None:
        self.queue.insert(0,element)

    def dequeue(self) -> None:
        self.queue.pop()

    def peek(self) -> Any:
        return self.queue[-1]

    def length(self) -> int:
        return len(self.queue)

    def to_list(self) -> list:
        return self.queue

queue = Queue([1,2,3,4,5])
print(queue.to_list())
queue.dequeue()
print(queue.to_list())
queue.enqueue(5)
print(queue.to_list())