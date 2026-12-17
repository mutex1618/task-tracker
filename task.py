import json
from datetime import datetime
from enum import Enum
from pathlib import Path

columns=["task_id","task_title","state","created_at","updated_at"]
states = ["in-progress","todo","done"]
def work_data(path:Path,mode,d):
    if mode =="r":
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)
        return data
    elif mode=="w":
        with open(path, "w") as file:
            json.dump(d, file, indent=4)

class State(Enum):
    inprogress=0
    done=1
    todo=2
class Task:
    task_id:int
    task_title:str
    state:State
    created_at:datetime
    updated_at:datetime
    path_of_json:Path
    def __init__(self,path):
        self.path_of_json=path
        self.state=State(0).name
        self.task_id = self.track_id()
    def track_id(self):
        data=work_data(self.path_of_json,"r",None)
        m=0
        for i in data:
            l=i.split("Task")
            i=int(l[1])
            m=max(i,m)
        return m+1
    def generate_name(self,idx):
        if idx is None:
            return "Task"+str(self.task_id)
        else:
            return "Task"+idx
    def check_exists(self,task_id):
        exists=False
        data=work_data(self.path_of_json,"r",None)
        task_name=self.generate_name(task_id)
        for i in data:
            if task_name in i:
                exists=True
        return exists
    def add(self,task_title):
        attributes = {}
        self.task_title=" ".join(task_title)
        self.created_at=str(datetime.now())
        self.updated_at=self.created_at
        task_name=self.generate_name(None)
        data=work_data(self.path_of_json,"r",None)
        for i in columns:
            attributes[i]=getattr(self,i)
        data[task_name]=attributes
        work_data(self.path_of_json,"w",data)
        print (f"Task added successfully (ID:{self.task_id })")
    def delete(self,task_id):
        task_name=self.generate_name(task_id[0])
        data=work_data(self.path_of_json,"r",None)
        if self.check_exists(task_id):
            data.pop(task_name)
        else:
            print("your task doesn't exist yet, please check the available tasks with list command or create one.") 
            return
        work_data(self.path_of_json,"w",data)
        print (f"Task removed successfully (ID:{task_id[0] })")
        
    def update(self,args:list):
        self.updated_at=datetime.now()
        task_id,task_title=args
        task_name=self.generate_name(task_id)
        data=work_data(self.path_of_json,"r",None)
        if self.check_exists(task_id):
            data[task_name]["task_title"]=task_title
        else:
            print("your task doesn't exist yet, please check the available tasks with list command or create one.") 
            return
        work_data(self.path_of_json,"w",data)
        print (f"Task {task_id } updated successfully")

    def mark(self,args):
        self.updated_at=datetime.now()
        state,task_id=args
        if state not in states:
          print("provided state isn't defined. avaialable states are in-progress, done and todo")  
          return
        task_name=self.generate_name(task_id)
        data=work_data(self.path_of_json,"r",None)
        if self.check_exists(task_id):
            data[task_name]["state"]=state
        else:
            print("your task doesn't exist yet, please check the available tasks with list command or create one.") 
            return
        work_data(self.path_of_json,"w",data)
        print (f"State of task (ID:{task_id }) updated successfully")
    
    def list(self,state):
        data=work_data(self.path_of_json,"r",None)
        format = json.dumps(data, indent=4)
        if len(state)==0:
            print(format)
            return
        elif state[0] not in states:
          print("provided state isn't defined. avaialable states are in-progress, done and todo")  
          return
        for v in data.values():
            if v["state"]==state[0]:
                task_name= self.generate_name(str(v["task_id"]))
                formatted = json.dumps(data[task_name], indent=4)
                print(formatted)
        

        

        


