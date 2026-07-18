

class Task:
    def __init__(self, title: str):
        self.title = title

    def __str__(self) -> str:
        return self.title