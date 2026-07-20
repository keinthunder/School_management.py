import json
from abc import ABC,abstractmethod
from pathlib import Path

database="school_data.json"
data={"students":[] , "teachers":[]}

if Path(database).exists():
    with open(database,'r') as file:
        content=file.read()
        data=json.loads(content)

def save():
    with open(database,'w') as file:
        json.dump(data,file,indent=4)

class persons(ABC):
    @abstractmethod
    def set_roles(self):
        pass
    @abstractmethod
    def register(self):
        pass
    @abstractmethod
    def show_details(self):
        pass
    @staticmethod
    def validate_email(email):
        if '@' in email and '.' in email:
            return True
        else:
            return False

class students(persons):
    def set_roles(self):
        return "Student"
    
    def register(self):
        name=input("enter your name:-")
        age=int(input("enter your age:-"))
        email=input("enter your email")
        roll_no=int(input("enter your roll number:-"))

        if not persons.validate_email(email):
            print("invalid email")
            return
        
        for i in data['students']:
            if i['Roll no']==roll_no:
                print("Student already exists")
                return
            
        data['students'].append({'Name':name,'Age':age,'Email':email,'Roll no':roll_no,'Grades':{}})
        save()
        print(f"Student {name} registered")

    def add_grades(self):
        roll_no=int(input("Tell the roll number:-"))
        subject=input("Enter subject:-")
        marks=float(input("Enter marks:-"))
        for i in data['students']:
            if i['Roll no']==roll_no:
                i['Grades'][subject]=marks
                save()
                print("Greades added successfully")
                return
        print("Student not found")

    def show_details(self):
        roll_no=int(input("Enter roll no:-"))
        for i in data['students']:
            if i['Roll no']==roll_no:
                grades=i['Grades']
                avg=sum(grades.values())/len(grades) if grades else 0

                print(f"\nName : {i['Name']}")
                print(f"Roll no : {i['Roll no']}")
                print(f"Grades : {grades}")
                print(f"Average : {avg}")
                return

        print("Student not found")


class teachers(persons):
    def set_roles(self):
        return "Teacher"
    
    def register(self):
        name=input("enter your name:-")
        age=int(input("enter your age:-"))
        email=input("enter your email:-")
        sub=input('Enter your subject:-')
        emp_id=int(input("enter your Emp_id:-"))

        if not persons.validate_email(email):
            print("invalid email")
            return
        
        for i in data['teachers']:
            if i['Emp_id']==emp_id:
                print("Teacher already exists")
                return
            
        data['teachers'].append({'Name':name,'Age':age,'Email':email,'Subject':sub,'Emp_id':emp_id})
        save()
        print(f"Teacher {name} registered")

    def show_details(self):
        emp_id=int(input("Enter Emp_id:-"))
        for i in data['teachers']:
            if i['Emp_id']==emp_id:

                print(f"\nName : {i['Name']}")
                print(f"Subject : {i['Subject']}")
                print(f"Emp_id : {i['Emp_id']}")
                return
                
        print("Teacher not found")



stud=students()
teach=teachers()

print("Press 1 to register a student")
print("Press 2 to register a teacher")
print("Press 3 to add marks of a student")
print("Press 4 for details of students")
print("Press 5 for detials of teachers")

choice=int(input("Please enter your choice"))


if choice==1:
    stud.register()
    
elif choice==2:
    teach.register()
elif choice==3:
    stud.add_grades()
elif choice==4:
    stud.show_details()
elif choice==5:
    teach.show_details()
