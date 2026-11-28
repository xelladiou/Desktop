#study planner
#I'm new to python,ai and internet research help me to make this project
#nothing is copy pasted from the internet or ai,but it helped me understand concepts used for this code(mostly json and the dates)
#version 1.0

from dataclasses import dataclass, asdict
from datetime import datetime, date
import json
import os

@dataclass
class Exam:
    subject:str
    examdate:str
    difficulty:str
    duration:int

filename="sp.json"
#sp study-panner

if os.path.exists(filename):
    with open(filename,"r") as file:
        data=json.load(file)

else:
    data={"tasks":[]}

today=date.today()
data["tasks"]=[
    i for i in data["tasks"]
    if date.fromisoformat(i["examdate"])>=today 
]
with open(filename, "w") as file:
    json.dump(data,file,indent=4)

print("\n\033[92mTASK PLANNER\033[0m")
print("\033[95mType 'add' to add a test\033[0m")
print("\033[91mType 'view' to see your test(s)\033[0m")
print("\033[93mType 'save' to save it\033[0m")
print("\033[94mType 'delete' to delete an exam\033[0m")
print("\033[96mType 'edit' or 'change' to edit an exam\033[0m")
#add edit to edit exam difficulty and date
#add ili

print("\033[97mType 'end' to finish\033[0m")

task=input("\033[92mWhat would you like to do next?:\033[0m").lower().strip()
while task.lower() != "end":

    if task.lower()== "add":
        subject=input("Enter subject:")
        examdate=input("Enter date(write the date in dd-mm-yyyy format):")
        try:    
            examdate=datetime.strptime(examdate,"%d-%m-%Y").date()
        except ValueError:
            print("Invalid date format,try again:")
        else:
            difficulty=input("Enter difficulty:")
            duration=input("Enter duration of the test:")
            #nexam=new exam
           
            nexam=Exam(subject,examdate.isoformat(),difficulty,duration)
            data["tasks"].append(asdict(nexam))
            with open(filename,"w") as file:
                json.dump(data,file,indent=4)
            print("saved succesfully")

    elif task.lower() == "save":#all of them have autosave so this is useless
        with open(filename, "w") as file:
            json.dump(data, file, indent=4)
        print("Saved successfully")

    elif task.lower() == "view":
        #add sort to print so first are the urgent and then by date
        today =date.today()      
        for i in data["tasks"]:
            ed=date.fromisoformat(i["examdate"])#ed=exam date
            dl=(ed-today).days#dl=days left
            urgent=i["difficulty"].lower()=="hard" or dl<4
        
            formatted=ed.strftime("%d-%m-%Y")
            line=f"{formatted} ({dl}days left) {i['duration']} minutes {i['subject']} ({i["difficulty"]})"
            if urgent:
                line+="---URGENT---"
            print(line)

    elif task.lower()=="delete":
        de=input("What exam you want to delete?:").strip()#de=delete exam
        before = len(data["tasks"])
        data["tasks"]=[
            i for i in data["tasks"]
            if i["subject"].lower() != de.lower()
        ]
        if len(data["tasks"]) < before:
            with open('data.json','w') as file:
                json.dump(data,file,indent=4)
            print(f"Deleted {de}.")
        else:
            print("Exam not found.")
                

    elif task.lower()=="edit" or "change":
        ee=input("What exam you want to edit?:").strip()#ee=edit exam
        found=None
        for i in data ["tasks"]:
            if i["subject"].lower()==ee.lower():
                found=i
                break
        if found is None:
            print("Exam not found")
        else:
            new=input("What do you want to change:")
            if new.lower()=="duration":
                found["duration"]=input("What is the duration of the exam:").strip()
            elif new.lower()=="difficulty":
                found["difficulty"]=input("What is the renewed difficulty of this exam:").strip()
            elif new.lower()=="date":
                newdate =input("What is the new date:").strip()
                try:
                    found["examdate"]=datetime.strptime(newdate,"%d-%m-%Y").date().isoformat()
                except ValueError:
                    print("Invalid date format.")
                    continue
            else:
                print("Wrong input.")
                continue
            with open(filename,"w") as file:
                json.dump(data,file,indent=4)
            print("Saved succesfully.")

    else:
        print("Unknown command")

    task = input("\033[92mWhat would you like to do next? \033[0m").lower().strip()
