# SEN 306 – Software Construction

### Student Information

**Name:** Solomon Azowenu

**Matric Number:** 2024/A/SENG/0146

**Department:** Software Engineering

**Email:** solomon.azowenu@miva.edu.ng

---

# Project Summary

This project involved designing and implementing a modular Python Task Manager application that demonstrates the practical use of three fundamental data structures: Stack, Queue, and Singly Linked List.

Each data structure was implemented in a separate module following software construction principles such as modularity, high cohesion, low coupling, readability, and maintainability.

The application demonstrates how these data structures interact in solving a real-world task management problem.

---

# Use of Each Data Structure

## Queue

The Queue stores newly created tasks.

Tasks are processed in the order they were added (First-In First-Out), ensuring fairness when handling pending work.

Operations demonstrated:

- Enqueue
- Dequeue
- Peek
- Display

---

## Stack

The Stack stores completed tasks.

Whenever a task is completed, it is pushed onto the stack. If the user decides to undo the last completed task, the task is popped from the stack and returned to the active task list.

Operations demonstrated:

- Push
- Pop
- Peek
- Display

---

## Singly Linked List

The Singly Linked List stores active tasks currently being worked on.

The application supports:

- Insert
- Delete
- Search
- Display

---

# Software Construction Principles Applied

## Modular Design

Each data structure was implemented in its own Python module, making the project easy to maintain and reuse.

---

## High Cohesion

Each class performs one clearly defined responsibility.

- Queue manages pending tasks.
- Stack manages completed tasks.
- Linked List manages active tasks.

---

## Low Coupling

The data structures are independent of one another.

The interaction between them is coordinated only through the main application, reducing dependencies.

---

## Readability

Meaningful names were used for classes, methods, and variables.

The code also includes docstrings and consistent formatting to improve readability.

---

## Conclusion

This project demonstrates how fundamental data structures can be combined to solve a practical software problem while following good software construction principles. The modular implementation makes the application easy to understand, maintain, and extend in the future.