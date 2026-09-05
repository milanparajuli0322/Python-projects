import datetime
import json
import os
import math 
import time

person=[]
ch="y"
profile_name=None
tup1=("food","transport","education","entertainment","rent","other expense")
tup2=("job","business","other income")
option={1:"Add transaction",2:"Delete transaction",3:"Update transaction",4:"View transactions"
        ,5:"Search transactions",6:"Category analysis",7:"Financial summary",8:"Profile"}

def create_or_login_profile():
    global person,profile_name
    if not(person==[]):
        print("Profiles :")
        for i in person:
            print(i["name"])
    else:
        print("No profiles to show")
    print("--------------------")

    if(person==[]):
        print("creating new profile :")
        name=input(f"enter name :")
        while any(i["name"]==name for i in person):
            print("profile name already exists")
            name=input("enter new name :")
        pw=input("enter the password :")
        person.append({"name":name,"password":pw})
        profile_name=name
        with open("profile.json","w") as fp:
            json.dump(person,fp,indent=4)
        print("-----profile logging in-----")
        print("--------------------")

    else:
        data=input("enter (create or login) profile? :").lower()
        while data!="create" and data!="login":
            print("enter create or login")
            data=input("enter (create or login) profile?").lower()

        if(data=="create"):
            print("creating new profile :")
            name=input(f"enter name :")
            while any(i["name"]==name for i in person):
                print("profile name already exists")
                name=input("enter new name :")
            pw=input("enter the password :")
            person.append({"name":name,"password":pw})
            profile_name=name
            with open("profile.json","w") as fp:
                json.dump(person,fp,indent=4)
            print("-----profile logging in-----")

        else:
            for j in range(0,10):
                attempts=3
                name=input("enter the profile name to login :")
                for i in range(len(person)):
                    if(name==person[i]["name"]):
                        while attempts!=0:
                            pws=input("enter the password :")
                            if(pws==person[i]["password"]):
                                profile_name=name
                                print("-----profile logging in-----")
                                break
                            else:
                                print("incorrect password")
                                attempts-=1
                                print("Remaining attempts :",attempts)
                                continue
                        break
                else:
                    print("-----profile not found-----")
                    continue
                if(attempts==0):
                    print("--------------------")
                    print("--Too many incorrect attempts--")
                    print("--Wait 1 minute to retry--")
                    for i in range(60,0,-1):
                        time.sleep(1)
                        print(f"--Time remains {i} sec--")
                    print("--------------------")
                else:
                    break
        print("--------------------")

def validation():
    while True:
        try:
            amount=float(input("enter amount :"))
            if amount<=0:
                print("Invalid amount")
                continue
            else:
                break
        except ValueError:
            print("Amount must be integer or float")

    types=input("enter income or expense :").lower()
    while(types!="income" and types!="expense"):
        print("Enter either income or expense")
        types=input("enter income or expense :").lower()
    else:
        if(types=="expense"):
            print("Choose categories :")
            for i in tup1:
                print(i,end=". ")
            print("\n")
            category=input("enter source of expense :").lower()
            while category not in tup1:
                print("enter category from list")
                category=input("enter source of expense :").lower()
        else:
            print("Choose categories :")
            for i in tup2:
                print(i,end=". ")
            print("\n")
            category=input("enter source of income :").lower()
            while category not in tup2:
                print("enter category from list")
                category=input("enter source of income :").lower()
    return types,amount,category
                
def add_transaction():
    global id
    if(transaction!=[]):
        id=transaction[-1]["id"]
    else:
        id="0"
    id=int(id)
    id+=1
    id=str(id)
    id=id.zfill(3)
    types,amount,category=validation()
    a=datetime.datetime.now()
    date=a.strftime("%x")
    transaction.append({"profile":profile_name,"id":id,"type":types,"amount":amount,"category":category,"date":date})
    with open("finance.json","w") as f:
        json.dump(transaction,f,indent=4)
    print("-----Transaction added-----")

def delete_transaction():
    ids=input("enter transaction id to delete :")
    for i in range(len(transaction)):
        if(transaction[i]["profile"]==profile_name and transaction[i]["id"]==ids):
            confirm=input("enter y to confirm-n to deny deletion :").lower()
            if(confirm=="y"):
                del transaction[i]
                print("-----Transaction deleted-----")
                with open("finance.json","w") as f:
                    json.dump(transaction,f,indent=4)
                return
            else:
                print("-----Deletion stopped-----")
                break
        else:
            continue
    else:
        print("Id doesn't exists")

def update_transaction():
    ids=input("enter transaction id to update :")
    for i in range(len(transaction)):
        if(transaction[i]["profile"]==profile_name and transaction[i]["id"]==ids):
            types,amount,category=validation()
            transaction[i]["type"]=types
            transaction[i]["amount"]=amount
            transaction[i]["category"]=category
            print("-----Transaction updated-----")
            with open("finance.json","w") as f:
                json.dump(transaction,f,indent=4)
            break
        else:
            continue
    else:
        print("Id doesn't exists")

def view_transactions():
    print(f"Showing all transactions, {profile_name}")
    print(f"{"ID":<10}{"TYPE":<10}{"AMOUNT":<10}{"CATEGORY":<14}{"DATE":<10}")
    found=False
    for i in transaction:
        if(i["profile"]==profile_name):
            found=True
            profile = i["profile"]
            id = i["id"]
            type = i["type"]
            amount = i["amount"]
            category = i["category"]
            date = i["date"]
            print(f"{id:<10}{type:<10}{amount:<10}{category:<14}{date:<10}")
        else:
            continue
    if(found==False):
        print("Nothing to show")

def searching(i):
    profile = i["profile"]
    id = i["id"]
    type = i["type"]
    amount = i["amount"]
    category = i["category"]
    date = i["date"]
    print(f"{id:<10}{type:<10}{amount:<10}{category:<14}{date:<10}")

def search_transactions():
    choice=input("enter (date or category) for searching :").lower()
    while(choice!="category" and choice!="date"):
        print("enter either date or category")
        choice=input("enter (date or category) for searching :").lower()
    if(choice=="category"):
        categories=input("enter category to search :").lower()
        print(f"{"ID":<10}{"TYPE":<10}{"AMOUNT":<10}{"CATEGORY":<14}{"DATE":<10}")
        found=False
        for i in transaction:
            if(i["profile"]==profile_name and i["category"]==categories):
                found=True
                searching(i)
            else:
                continue
        if(found==False):
            print("Invalid category-Nothing to show")

    else:
        date=input("enter date to search(MM/DD/YY) :")
        print(f"{"ID":<10}{"TYPE":<10}{"AMOUNT":<10}{"CATEGORY":<14}{"DATE":<10}")
        found=False
        for i in transaction:
            if(i["profile"]==profile_name and i["date"]==date):
                found=True
                searching(i)
            else:
                continue
        if(found==False):
            print("Invalid category-Nothing to show")

def category_analysis():
    sets=set()
    dct={"job":0,"business":0,"other income":0,"food":0,"transport":0,"education":0,"entertainment":0,"rent":0,"other expense":0}
    for i in transaction:
        if(i["profile"]==profile_name):
            sets.add(i["category"])
            for j in dct.keys():
                if(i["category"]==j):
                    dct[j]+=i["amount"]
                else:
                    continue
        else:
            continue
    print("Categories used :")
    for i in sets:
        print(i,end=". ")
    print("\n")
    print("Categories amount :")
    for i in dct.keys():
        if(dct[i]==0):
            continue
        else:
            print(i,":",dct[i])

def financial_summary():
    incomes=0
    count=0
    expense=0
    print("===========================================")
    txt=f"Analysing {profile_name}'s Financial Summary"
    print(txt.center(30," "))
    print("===========================================")
    for i in transaction:
        if(i["profile"]==profile_name):
            if(i["type"]=="expense"):
                expense+=i["amount"]
                count+=1
            else:
                incomes+=i["amount"]
    if(count==0):
        count=1
    print(f"Total income             :",incomes)
    print(f"Total expense            :",expense)
    print(f"Current balance          :",incomes-expense)
    print(f"Approx average expense   :",math.ceil(expense/count))

def load_data():
    if os.path.exists("finance.json"):
        with open("finance.json","r") as f:
            if os.path.getsize("finance.json")==0:
                return []
            else:
                try:
                    return json.load(f)
                except json.decoder.JSONDecodeError:
                    print("file is currently unavailable")
                    exit()
    else:
        with open("finance.json","w") as f:
            json.dump([],f)
        return []

def load_profiles():
    if os.path.exists("profile.json"):
            with open("profile.json","r") as f:
                if os.path.getsize("profile.json")==0:
                    return []
                else:
                    try:
                        return json.load(f)
                    except json.decoder.JSONDecodeError:
                        print("file is currently unavailable")
                        exit()
    else:
        with open("profile.json","w") as fp:
            json.dump([],fp)
        return []

transaction=load_data()
person=load_profiles()

def title(txt):
    print("===============================================")
    print(txt.center(40," "))
    print("===============================================")
txt="FINANCE MANAGER"
title(txt)

create_or_login_profile()
while profile_name!=None:
    while ch=="y":
        while True:
            try:
                for i,j in option.items():
                    print(i,j)
                options=int(input("enter option :"))
                if not(isinstance(options,int)):
                    raise ValueError
            except ValueError:
                print("option should be integer")
            else:
                match options:
                    case 1:
                        print("--------------------")
                        add_transaction()
                        print("--------------------")
                    case 2:
                        print("--------------------")
                        delete_transaction()
                        print("--------------------")
                    case 3:
                        print("--------------------")
                        update_transaction()
                        print("--------------------")
                    case 4:
                        print("--------------------")
                        view_transactions()
                        print("--------------------")
                    case 5:
                        print("--------------------")
                        search_transactions()
                        print("--------------------")
                    case 6:
                        print("--------------------")
                        category_analysis()
                        print("--------------------")
                    case 7:
                        print("--------------------")
                        financial_summary()
                        print("--------------------")
                    case 8:
                        print("--------------------")
                        ch=input("enter (y to stay logged-l to logout of-n to exit) profile :").lower()
                        if(ch=="y"):
                            continue
                        elif(ch=="l"):
                            print("--------------------")
                            txt="FINANCE MANAGER"
                            title(txt)
                            create_or_login_profile()
                        else:
                            break
                    case _:
                        print("Invalid option")
                        print("--------------------")
    else:
        print("Thanks for using")
        print("--------------------")
        break
else:
    print("Unable to log in")
    print("--------------------")
