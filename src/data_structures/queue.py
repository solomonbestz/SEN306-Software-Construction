

class Queue:
    """FIFO (FIRST IN FIRST OUT)"""
    def __init__(self):
        self._items = []

    def enqueue(self, item):
        self._items.append(item)

    def dequeue(self):
        if self.is_empty():
            return None
        return self._items.pop(0)
    
    def peek(self):
        if self.is_empty():
            return None
        return self._items[0]

    def is_empty(self):
        return len(self._items) == 0
    
    def display(self):
        return [str(item) for item in self._items]