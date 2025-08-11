#create a to do list 

class Task: 
    def __init__(self, title): 
        self.title=title
        self.done= False 

    def finished(self):
        self.done=True  
    
class TaskList: 
    def __init__(self): 
        self.tasks=[] 
        
    def new(self, title): 
        self.tasks.append(Task(title)) 
    
    def add(self): 
        if not self.tasks:
            print("No tasks yet.") 
            return 
        
        for i, t in enumerate(self.tasks, start=1):
            status= "\u2714" if t.done else "."
            print (f"{i}. {status} {t.title}") 
            
    def completed(self, index):
        if 0<=index < len(self.tasks) : 
            self.tasks[index].finished() 
            
todo=TaskList() 

while True:
    user_input=input("\nadd/list/done/exit: ").strip().lower()
    if user_input=="add": 
        title=input("Task:") 
        todo.new(title)
    elif user_input=="list": 
        todo.add() 
    elif user_input=="done": 
        num=int(input("Task number:"))-1
        todo.completed(num) 
    elif user_input=="exit":
        break 
    else: 
        print("Unrecognized user input.")
        
    