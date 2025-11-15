from typing import List

class Storage:
    def __init__(self):
        self.tasks = []

    def add_task(self, name:str) -> bool:
        if name in self.tasks: return False
        self.tasks.append(name)
        return True

    def delete_task(self, name:str) -> bool:
        if name not in self.tasks: return False
        self.tasks.remove(name)
        return True

    def view_tasks(self) -> List:
        return self.tasks
