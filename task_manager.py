class TaskManager:

    def __init__(self):
        self.tasks = []
        self.file = "tasks.txt"
        self.load_tasks()

    def add_task(self, task):
        self.tasks.append(task)
        self.save_tasks()

    def list_tasks(self):
        if not self.tasks:
            print("Nenhuma tarefa.")
            return

        for i, task in enumerate(self.tasks):
            print(f"{i} - {task}")

    def remove_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks.pop(index)
            self.save_tasks()
        else:
            print("Índice inválido")

    def save_tasks(self):
        with open(self.file, "w") as f:
            for task in self.tasks:
                f.write(task + "\n")

    def load_tasks(self):
        try:
            with open(self.file, "r") as f:
                self.tasks = [line.strip() for line in f]
        except FileNotFoundError:
            self.tasks = []