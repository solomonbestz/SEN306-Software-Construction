# SEN306 Software Construction

## Task Manager Application

A simple modular Python application demonstrating the implementation and interaction of three fundamental data structures:

- Stack
- Queue
- Singly Linked List

This project was developed as part of the SEN306 Software Construction Tutor-Marked Assessment.

---

## Project Structure

```text
src/
├── data_structures/
│   ├── stack.py
│   ├── queue.py
│   └── linked_list.py
│
├── models/
│   └── task.py
│
main.py
README.md
```

---

## Features

- Create tasks
- Add tasks to a queue
- Process queued tasks into an active task list
- Complete tasks
- Undo completed tasks
- Display all data structures

---

## Data Structures Used

### Queue

Used for managing newly created tasks in First-In First-Out (FIFO) order.

### Stack

Used for storing completed tasks to support undo functionality using Last-In First-Out (LIFO).

### Singly Linked List

Used for maintaining the list of active tasks.

---

## Requirements

- Python 3.14+
- uv

---

## Installation

Clone the repository

```bash
git clone https://github.com/solomonbestz/SEN306-Software-Construction.git
cd SEN306-software-construction
```

Install dependencies

```bash
uv sync
```

---

## Run

```bash
uv run main.py
```

---

## Author

Solomon Azowenu

Matric No.: 2024/A/SENG/0146

Department: Software Engineering

MIVA Open University