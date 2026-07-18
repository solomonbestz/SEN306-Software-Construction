
"""
SEN 306 - Software Construction

Task Manager Application

Demonstrates:

- Queue
- Stack
- Singly Linked List
"""


from src.models.task import Task
from src.data_structures.queue import Queue
from src.data_structures.stack import Stack
from src.data_structures.linked_list import SinglyLinkedList


def print_heading(title: str):
    print("\n" + "=" * 50)
    print(title)
    print("=" * 50)


def main():
    task_queue = Queue()
    active_tasks = SinglyLinkedList()
    completed_tasks = Stack()

    """
    Create Tasks
    """

    task1: Task = Task("Complete SEN306 Assignment")
    task2: Task = Task("Attend Software Construction Class")
    task3: Task = Task("Push Project to Github")


    """
    Demonstrate Queue
    """

    print_heading("Adding Tasks To Queue")

    task_queue.enqueue(task1)
    task_queue.enqueue(task2)
    task_queue.enqueue(task3)

    print("Queue:")
    print(task_queue.display())

    # ---------------------------------
    # Process Queue
    # ---------------------------------

    print_heading("Processing Queue Into Active Task List")

    while not task_queue.is_empty():
        task = task_queue.dequeue()
        active_tasks.insert(task)
        print(f"Processed: {task}")

    print("\nActive Tasks:")
    print(active_tasks.display())

    # ---------------------------------
    # Complete a Task
    # ---------------------------------

    print_heading("Completing A Task")

    task = active_tasks.search("Complete SEN306 Assignment")

    if task:
        active_tasks.delete(task.title)
        completed_tasks.push(task)

        print(f"Completed: {task}")

    print("\nRemaining Active Tasks:")
    print(active_tasks.display())

    print("\nCompleted Stack:")
    print(completed_tasks.display())

    # ---------------------------------
    # Undo
    # ---------------------------------

    print_heading("Undo Last Completed Task")

    task = completed_tasks.pop()

    if task:
        active_tasks.insert(task)
        print(f"Restored: {task}")

    print("\nActive Tasks:")
    print(active_tasks.display())

    print("\nCompleted Stack:")
    print(completed_tasks.display())


if __name__ == "__main__":
    main()