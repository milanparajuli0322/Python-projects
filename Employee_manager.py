import json
import os
import re
print("Employee management system")

lst=[]
dct={1:"add",2:"display",3:"search",4:"delete",5:"update",6:"statistics",7:"sort",8:"exit"}

class employee:
    def __init__(self,name,id,department,salary,phone,email):
        self.name=name
        self.id=id
        self.department=department
        self.__salary=salary
        self.contact=self.contact(phone,email)
    def update(self,name,department,salary,phone,email):
        self.name=name
        self.department=department
        self.__salary=salary
        self.contact.phone=phone
        self.contact.email=email
    def get(self):
        return self.__salary
    def set(self,salary):
        if(salary>=0):
            self.__salary=salary
        else:
            print("invalid salary")
    class contact:
        def __init__(self,phone,email):
            self.phone=phone
            self.email=email

class manager(employee):
    def __init__(self, name, id, department, salary,team_size,phone,email):
        super().__init__(name, id, department, salary,phone,email)
        self.team_size=team_size
        lst.append(self)
    def display(self):
        print(f"manager :{self.name}-{self.id}-{self.department}-{self.get()}-{self.team_size}-{self.contact.phone}-{self.contact.email}")
    def update(self,name,department,salary,team_size,phone,email):
        super().update(name,department,salary,phone,email)
        self.team_size=team_size

class hr(employee):
    def __init__(self, name, id, department, salary,recruits,phone,email):
        super().__init__(name, id, department, salary,phone,email)
        self.recruits=recruits
        lst.append(self)
    def display(self):
        print(f"hr :{self.name}-{self.id}-{self.department}-{self.get()}-{self.recruits}-{self.contact.phone}-{self.contact.email}")
    def update(self,name,department,salary,recruits,phone,email):
        super().update(name,department,salary,phone,email)
        self.recruits=recruits

class staff(employee):
    def __init__(self, name, id, department, salary,work_area,phone,email):
        super().__init__(name, id, department, salary,phone,email)
        self.work_area=work_area
        lst.append(self)
    def display(self):
        print(f"staff :{self.name}-{self.id}-{self.department}-{self.get()}-{self.work_area}-{self.contact.phone}-{self.contact.email}")
    def update(self,name,department,salary,work_area,phone,email):
        super().update(name,department,salary,phone,email)
        self.work_area=work_area

def save_data():
    listing = []
    for i in lst:
        if isinstance(i, manager):
            listing.append({
                "type": "manager",
                "name": i.name,
                "id": i.id,
                "department": i.department,
                "salary": i.get(),
                "team_size": i.team_size,
                "phone":i.contact.phone,
                "email":i.contact.email
            })
        elif isinstance(i, hr):
            listing.append({
                "type": "hr",
                "name": i.name,
                "id": i.id,
                "department": i.department,
                "salary": i.get(),
                "recruits": i.recruits,
                "phone":i.contact.phone,
                "email":i.contact.email
            })
        elif isinstance(i, staff):
            listing.append({
                "type": "staff",
                "name": i.name,
                "id": i.id,
                "department": i.department,
                "salary": i.get(),
                "work_area": i.work_area,
                "phone":i.contact.phone,
                "email":i.contact.email
            })
    with open("employee.json", "w") as f:
        json.dump(listing, f, indent=4)

def load_data():
    if(os.path.exists("employee.json")):
        with open("employee.json","r") as f:
            if(os.path.getsize("employee.json")==0):
                return []
            else:
                try:
                    data=json.load(f)
                    for i in data:
                        if i["type"]=="manager":
                            manager(i["name"],i["id"],i["department"],i["salary"],i["team_size"],i["phone"],i["email"])

                        elif i["type"] == "hr":
                            hr(i["name"],i["id"],i["department"],i["salary"],i["recruits"],i["phone"],i["email"])

                        elif i["type"] == "staff":
                            staff(i["name"],i["id"],i["department"],i["salary"],i["work_area"],i["phone"],i["email"])
                except json.decoder.JSONDecodeError:
                    print("file is currently unavailable")
                    exit()
    else:
        with open("employee.json","w") as f:
            json.dump([],f)
load_data()

def validation():
    while True:
        name=input("enter the name :").lower()
        if not(re.fullmatch(r"[a-z ]+",name)):
            print("invalid name")
            continue
        break
    while True:
        department=input("enter the department :").lower()
        if not(re.fullmatch(r"[a-z ]+",department)):
            print("invalid department")
            continue
        break
    while True:
        try:
            salary=float(input("enter the salary :"))
            if not(salary>=0):
                print("invalid salary")
                continue
            break
        except ValueError:
            print("invalid salary")
    while True:
        phone=input("enter phone number :")
        if not(re.fullmatch(r"\d{10}",phone)):
            print("invalid phone number")
            continue
        break
    while True:
        email=input("enter the gmail :")
        if not(re.fullmatch(r"[A-Za-z0-9._]+@gmail\.com$",email)):
            print("invalid email")
            continue
        break
    return name,department,salary,phone,email

def manage():
    while True:
        try:
            team_size=int(input("enter team size :"))
            if not(team_size>=0):
                print("invalid team size")
                continue
            break
        except ValueError:
            print("invalid team size")
    return team_size

def Hr():
    while True:
            try:
                recruits=int(input("enter number of recruits :"))
                if not(recruits>=0):
                    print("invalid recruits")
                    continue
                break
            except ValueError:
                print("invalid recruits")
    return recruits

def generate_id():
    lists=[]
    if(lst==[]):
        id="0"
    else:
        for i in lst:
            lists.append(int(i.id))
        id=max(lists)
    id=int(id)+1
    id=str(id).zfill(3)
    return id

def add():
    id=generate_id()
    name,department,salary,phone,email=validation()
    while True:
        choose=input("choose manager or hr or staff :").lower()
        if not(choose=="manager" or choose=="hr" or choose=="staff"):
            print("invalid input")
            continue
        break
    if(choose=="manager"):
        team_size=manage()
        p=manager(name,id,department,salary,team_size,phone,email)
    elif(choose=="hr"):
        recruits=Hr()
        p=hr(name,id,department,salary,recruits,phone,email)
    elif(choose=="staff"):
        while (work_area:=input("enter work area :"))=="":
            print("work area is mandatory")
        p=staff(name,id,department,salary,work_area,phone,email)
    p.display()
    save_data()

def display():
    print("Displaying all :")
    for i in lst:
        i.display()

def search():
    while True:
        choose=input("choose to search by id or name or department :").lower()
        if choose not in("id","name","department"):
            print("invalid option chosen")
            continue
        break
    counts=0
    if(choose=="id"):
        id=input("enter id to search :")
    elif(choose=="name"):
        name=input("enter name to search :").lower()
    elif(choose=="department"):
        department=input("enter department to search :").lower()
    for i in lst:
        if(choose=="id" and i.id==id):
            counts+=1
            i.display()
            break
        elif(choose=="name" and i.name.lower()==name):
            counts+=1
            i.display()
        elif(choose=="department" and i.department.lower()==department):
            counts+=1
            i.display()
    if(counts==0):
        print("person with this infomation doesn't exists")

def delete():
    id=input("enter id to delete employee :")
    for i in lst:
        if(i.id==id):
            a=input("y to confirm n to stop")
            if(a=="y"):
                lst.remove(i)
                print("id removed")
                save_data()
                break
            elif(a=="n"):
                print("id didn't removed")
                break
            else:
                print("invalid input")
                break
    else:
        print("id doesn't exists")

def update():
    id=input("enter id to update :")
    for i in lst:
        if(i.id==id):
            name,department,salary,phone,email=validation()
            if(isinstance(i,manager)):
                team_size=manage()
                i.update(name,department,salary,team_size,phone,email)
            elif(isinstance(i,hr)):
                recruits=Hr()
                i.update(name,department,salary,recruits,phone,email)
            elif(isinstance(i,staff)):
                while (work_area:=input("enter work area :"))=="":
                    print("work area is mandatory")
                i.update(name,department,salary,work_area,phone,email)
            print("id updated")
            save_data()
            break
    else:
        print("id doesn't exists")

def statistics():
    count=0
    managers=0
    hrs=0
    staffs=0
    total=0
    lsts=[]
    teams=0
    recruit=0
    dcts={}
    for i in lst:
        count+=1
        total+=i.get()
        lsts.append(i.get())
        if(isinstance(i,manager)):
            managers+=1
            teams+=i.team_size
        elif(isinstance(i,hr)):
            hrs+=1
            recruit+=i.recruits
        elif(isinstance(i,staff)):
            staffs+=1
        if(i.department not in dcts):
            dcts[i.department]=1
        else:
            dcts[i.department]+=1
    print("-----Employee statistics-----")
    print()
    print("Total employees :",count)
    print("managers :",managers)
    print("hr :",hrs)
    print("staffs :",staffs)
    print()
    if(count>0):
        highest=max(lsts)
        lowest=min(lsts)
        average=total/count
        print("average salary :",average)
        print("higest salary :",highest)
        print("lowest salary :",lowest)
    else:
        print("no salary statistics available")
    print()
    print("employees by department :")
    for i,j in dcts.items():
        print(i,":",j)
    print()
    print("total people managed :",teams)
    print("total recruits handled :",recruit)

def sort():
    sorts=input("choose to sort (salary, id, name) :")
    if(sorts=="salary"):
        sorted_list=sorted(lst,key=lambda x:x.get())
    elif(sorts=="id"):
        sorted_list=sorted(lst,key=lambda x:x.id)
    elif(sorts=="name"):
        sorted_list=sorted(lst,key=lambda x:x.name)
    if(sorts in("salary","id","name")):
        for i in sorted_list:
            i.display()
    else:
        print("invalid input")

while True:
    try:
        for i,j in dct.items():
            print(i,":",j)
        option=int(input("enter the option number :"))
    except ValueError:
        print("invalid option")
    else:
        match option:
            case 1:
                print("--------------------")
                add()
                print("--------------------")
            case 2:
                print("--------------------")
                display()
                print("--------------------")
            case 3:
                print("--------------------")
                search()
                print("--------------------")
            case 4:
                print("--------------------")
                delete()
                print("--------------------")
            case 5:
               print("--------------------")
               update()
               print("--------------------")
            case 6:
                print("--------------------")
                statistics()
                print("--------------------")
            case 7:
                print("--------------------")
                sort()
                print("--------------------")
            case 8:
                print("--------------------")
                ch=input("enter y to continue n to break")
                if(ch=="y"):
                    print("--------------------")
                    continue
                elif(ch=="n"):
                    print("--------------------")
                    break
                else:
                    print("--------------------")
                    print("invalid option")
                    print("--------------------")
            case _:
                print("--------------------")
                print("option not available")
                print("--------------------")
