
class Stack:
    """LIFO (LAST IN FIRST OUT)"""
    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if self.is_empty():
            return None
        return self._items.pop()
    
    def peek(self):
        if self.is_empty():
            return None
        return self._items[-1]
    
    def is_empty(self):
        return len(self._items) == 0
    
    def display(self):
        return [str(item) for item in reversed(self._items)]