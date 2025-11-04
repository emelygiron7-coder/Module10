class Todo:
    def __init__(self):
        self._task_list =list()
    def addTask(self, task):
        self._task_list.append(task)
    def removeTask(self, task):
        raise NotImplementedError 
    #abstract class force programmers to create a subclass
    def __repr__(self):
        return f"Task List: {self._task_list}"
    