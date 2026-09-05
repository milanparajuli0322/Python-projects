import datetime
print("~~~Expense tracker~~~")

def validation():
    name=(input("Name? :").capitalize())
    while(name==""):
        name=(input("Input Name in Letters! :").capitalize())

    try:
        income = input("Income in Numbers! RS :").strip()
        while(income=="" or float(income)<=0):
            print("Input Income Properly! RS :")
            income = input("Income in Numbers Only! RS :")
    except ValueError:
        while(isinstance(income,str) or isinstance(income,bool) or isinstance(income,complex) ):
            income = input("Income in Numbers Only! RS :")

    try:
        budget = input("Budget in Numbers! RS :").strip()
        while(budget=="" or budget==str() or float(budget)<=0.0 or float(budget)>=float(income)):
            print("Input Budget Properly! RS :")
            budget=input("Budget in Numbers! RS :")
    except ValueError:
        while(isinstance(budget,str) or isinstance(budget,bool) or isinstance(budget,complex)):
            budget=input("Budget in Numbers Only! RS :")

    return name,income,budget

def process(budget,income):
    budget=float(budget)
    income=float(income)
    choice="y"
    mydict={"Food":{},"Travel":{},"Rent":{},"Others":{}}
    expense=0
    count=budget
    Category={"1":"Food","2":"Travel","3":"Rent","4":"Others"}
    while choice=="y":
        for x,y in Category.items():
            print(f"{x} : {y}")
        category_num = input("Category Number? :")
        if(category_num not in Category):
            print("Invalid Choice")
            continue

        number_expenses = int(input("Number Of Expenses? :"))
        for i in range(number_expenses):
            expense_name=input(f"Input {i+1} Expense name! :").capitalize() 
            try:
                value = input(f"Input {i+1} Expense in Numbers! RS:").strip()
                while (value=="" or float(value)<=0 or float(value)>=income):
                    print("Invalid Price")
                    value = input(f"{i+1} Expense in Numbers Only! RS:")
            except ValueError:
                while(isinstance(value,str)):
                    value = input(f"{i+1} Expense in Numbers Only! RS:")

            value=float(value)
            count-=value
            expense+=value
            print(f"Budget Remains RS : {count}")
            times=datetime.datetime.now()
            real,imagi=str(times).split(".")
            day=str(times.strftime("%A"))
            time=day+"-"+real
            mydict[Category[category_num]][expense_name]={"Price" : value,"Time" : time}

        choice = input("Again Add Expense : y :\nDisplay Summary : Press Enter:").lower()
        if(choice=="y"):
            continue
        else:
            return expense,mydict
        
def display(name,income,budget,expense,mydict):
    savings=0
    amount=float(budget)-expense
    savings=float(income)-expense
    with open("ET.txt","a") as f:
        f.write(f"Name : {name}\nIncome RS  : {income}\nBudget RS  : {budget}\nExpense RS : {expense}\nBalance RS : {savings}")
        f.write(f"\nBudget exceeds by {amount}"if(expense>float(budget))else(f"\nBudget Remains by {amount} "))
        f.write("\n----Expense History----")
        for w,x in mydict.items():
            f.write(f"\n{w} :")
            for y,z in x.items():
                f.write(f"\n-{y} Rs : {z.get("Price")} -: {z.get("Time")}")
        f.write("\n---------------------")
    print("--------Summary--------")
    with open("ET.txt","r") as f:
        print(f.read())
                               
name,income,budget=validation()
expense,mydict=process(budget,income)
display(name,income,budget,expense,mydict)