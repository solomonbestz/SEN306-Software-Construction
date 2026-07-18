
class Node:
    """Represents a node in the linked list"""

    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None
    
    def insert(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return
        
        current = self.head

        while current.next:
            current = current.next

        current.next = new_node

    def delete(self, title):
        current = self.head
        previous = None

        while current:
            if current.data.title == title:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next
                return True
            
            previous = current
            current = current.next
        
        return False
    
    def search(self, title):
        current = self.head

        while current:
            if current.data.title == title:
                return current.data
            
            current = current.next

        return None
    
    def display(self):
        tasks = []

        current = self.head

        while current:
            tasks.append(str(current.data))
            current = current.next

        return tasks
    
    
            
    
