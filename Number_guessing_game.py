import random
print("~~~NUMBER GUESSING GAME~~~")
name=(input("Enter Player name :").capitalize())
while(name==""):
    name=(input("Enter Player Name :").capitalize())

def main():
    mydict={"1":"Very Easy","2":"Easy","3":"Intermediate","4":"Hard","5":"Expert"}
    for x,y in mydict.items():
        print(f"{x} : {y}")
    b=input("Enter hardness level 1-5 :")
    while(b not in mydict):
        print("Invalid Choice")
        b=input("Enter hardness level 1-5 :")
        continue
    match b:
        case "1":
            limit=50
            Hardness="Very Easy"
        case "2":
            limit=200
            Hardness="Easy"
        case "3":
            limit=500
            Hardness="Intermediate"
        case "4":
            limit=1000
            Hardness="Hard"
        case "5":
            limit=1500
            Hardness="Expert"
    return limit,Hardness

def process(limit,Hardness):
    a="y"
    print(f"--Game-Begins-Mode-{Hardness}--")
    try:
        attempts=int(input("Enter attempts :"))
        while(attempts<=0 or attempts>15):
            attempts=int(input("Enter attempts :"))
    except ValueError:
        attempts=10
        print(f"Attempt Automatically set to {attempts}")
    count=1
    RN=random.randint(0,limit)
    chosen=attempts
    while a =="y":
        attempts=attempts
        if attempts == 0:
            print("You Lose")
            with open("NGG.txt", "a") as f:
                f.write(f"\n-Game Over : {name}\nMode : {Hardness}\nNo Attempts Left!\nAttempts Choosen : {chosen}\n--------------------")
            a=input("Play Game?: y :\nSelect modes?: s :\nShow summary?: Press Enter :").lower()
            if(a=="y"):
                return process(limit,Hardness)
            elif(a=="s"):
                limit,Hardness=main()
                return process(limit,Hardness)
            else:
                with open("NGG.txt", "r") as f:
                    print(f.read())
        else:
            try:
                Guess=int(input(f"Enter the guess from 0-{limit} :"))
            except ValueError:
                print("Enter Number Only! :")
                continue
            if Guess==RN:
                print("You Win")
                with open("NGG.txt","a") as f:
                    f.write(f"-Game completed : {name}\nMode : {Hardness}\nScore : {count}\nAttempts Chosen : {chosen}\n--------------------")
                a=input("Play Game?: y :\nSelect modes?: s :\nShow summary?: Press Enter :").lower()
                if(a=="y"):
                    return process(limit,Hardness)
                elif(a=="s"):
                    limit,Hardness=main()
                    return process(limit,Hardness)
                else:
                    with open("NGG.txt", "r") as f:
                        print(f.read())
                    limit,Hardness=main()
            elif Guess<RN:
                print(f"{Guess} is low")  
            else:
                print(f"{Guess} is high")
            count=count+1
            attempts=attempts-1
            print(f"Attempts left : {attempts}")
    
limit,Hardness=main()
process(limit,Hardness)