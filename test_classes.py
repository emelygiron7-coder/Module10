def main():
    from todo import Todo
    todo = Todo()
    todo.addTask("Make the bed")
    todo.addTask("Do hw")
    todo.addTask("Go to gym")
    print(repr(todo))
    #The SchoolTask class
    from schooltasks import SchoolTasks
    school = SchoolTasks()
    school.addTask("11/2/2025", "Write Essay")
    school.addTask("5/28/2025", "Have a bday party")
    school.addTask("07/24/2025", "Eat")
    print(repr(school))
    print(school)
#the tasktracker class
    from tasktracker import TaskTracker
    tracker = TaskTracker()
    tracker.addTask("11/01/2025", "Workout for the day", "12/1/2025")
    tracker.addTask("12/23/2025","Go to gym", "12/23/2025")
    tracker.addTask("3/23/2025", "Finish hw","3/24/2025")
    print(repr(tracker))
    tracker.removeTask("Go to gym")
    print(repr(tracker))
#call generate list
    generate_list(todo)
    generate_list(school) 
    generate_list(tracker)   

def generate_list(t):
    from todo import Todo
    if not isinstance(t,Todo):
            print("not Todo List")
            return NotImplemented
    print("Generate List Function")
    print(t)


    main()