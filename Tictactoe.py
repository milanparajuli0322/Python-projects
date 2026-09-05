import random

lst1=["-","-","-"]
lst2=["-","-","-"]
lst3=["-","-","-"]
lst=[]
player_score=0
computer_score=0
player1_score=0
player2_score=0
playing=True
win=None

def board():
    print(lst1)
    print(lst2)
    print(lst3)

def logic1(index,choice):
    if(index==1 or index==2 or index==3):
        index-=1
        lst1[index]=choice
    elif(index==4 or index==5 or index==6):
        index-=4
        lst2[index]=choice
    elif(index==7 or index==8 or index==9):
        index-=7
        lst3[index]=choice
    return lst1,lst2,lst3

def logic2():
    found=False
    win=None

    if(lst1[0]==lst1[1]==lst1[2]=="x"):
        print("x player wins")
        found=True
        win="x"
    elif(lst1[0]==lst1[1]==lst1[2]=="o"):
        print("o player wins")
        found=True
        win="o"
    elif(lst2[0]==lst2[1]==lst2[2]=="x"):
        print("x player wins")
        found=True
        win="x"
    elif(lst2[0]==lst2[1]==lst2[2]=="o"):
        print("o player wins")
        found=True
        win="o"
    elif(lst3[0]==lst3[1]==lst3[2]=="x"):
        print("x player wins")
        found=True
        win="x"
    elif(lst3[0]==lst3[1]==lst3[2]=="o"):
        print("o player wins")
        found=True
        win="o"
    elif(lst1[0]==lst2[0]==lst3[0]=="x"):
        print("x player wins")
        found=True
        win="x"
    elif(lst1[0]==lst2[0]==lst3[0]=="o"):
        print("o player wins")
        found=True
        win="o"
    elif(lst1[1]==lst2[1]==lst3[1]=="x"):
        print("x player wins")
        found=True
        win="x"
    elif(lst1[1]==lst2[1]==lst3[1]=="o"):
        print("o player wins")
        found=True
        win="o"
    elif(lst1[2]==lst2[2]==lst3[2]=="x"):
        print("x player wins")
        found=True
        win="x"
    elif(lst1[2]==lst2[2]==lst3[2]=="o"):
        print("o player wins")
        found=True
        win="o"
    elif(lst1[0]==lst2[1]==lst3[2]=="x"):
        print("x player wins")
        found=True
        win="x"
    elif(lst1[0]==lst2[1]==lst3[2]=="o"):
        print("o player wins")
        found=True
        win="o"
    elif(lst1[2]==lst2[1]==lst3[0]=="x"):
        print("x player wins")
        found=True
        win="x"
    elif(lst1[2]==lst2[1]==lst3[0]=="o"):
        print("o player wins")
        found=True
        win="o"
    elif(len(lst)==9):
        print("draw")
        found=True
        win="p"
    return found,win

def logic3():
    if(lst1[0]==lst1[1]=="x" and lst1[2]=="-"):
        computer=3
    elif(lst1[0]==lst1[2]=="x" and lst1[1]=="-"):
        computer=2
    elif(lst1[1]==lst1[2]=="x" and lst1[0]=="-"):
        computer=1
    elif(lst2[0]==lst2[1]=="x" and lst2[2]=="-"):
        computer=6
    elif(lst2[0]==lst2[2]=="x" and lst2[1]=="-"):
        computer=5
    elif(lst2[1]==lst2[2]=="x" and lst2[0]=="-"):
        computer=4
    elif(lst3[0]==lst3[1]=="x" and lst3[2]=="-"):
        computer=9
    elif(lst3[0]==lst3[2]=="x" and lst3[1]=="-"):
        computer=8
    elif(lst3[1]==lst3[2]=="x" and lst3[0]=="-"):
        computer=7
    elif(lst1[0]==lst2[0]=="x" and lst3[0]=="-"):
        computer=7
    elif(lst1[0]==lst3[0]=="x" and lst2[0]=="-"):
        computer=4
    elif(lst2[0]==lst3[0]=="x" and lst1[0]=="-"):
        computer=1
    elif(lst1[1]==lst2[1]=="x" and lst3[1]=="-"):
        computer=8
    elif(lst1[1]==lst3[1]=="x" and lst2[1]=="-"):
        computer=5
    elif(lst2[1]==lst3[1]=="x" and lst1[1]=="-"):
        computer=2
    elif(lst1[2]==lst2[2]=="x" and lst3[2]=="-"):
        computer=9
    elif(lst1[2]==lst3[2]=="x" and lst2[2]=="-"):
        computer=6
    elif(lst2[2]==lst3[2]=="x" and lst1[2]=="-"):
        computer=3
    elif(lst1[0]==lst2[1]=="x" and lst3[2]=="-"):
        computer=9
    elif(lst1[0]==lst3[2]=="x" and lst2[1]=="-"):
        computer=5
    elif(lst2[1]==lst3[2]=="x" and lst1[0]=="-"):
        computer=1
    elif(lst1[2]==lst2[1]=="x" and lst3[0]=="-"):
        computer=7
    elif(lst1[2]==lst3[0]=="x" and lst2[1]=="-"):
        computer=5
    elif(lst2[1]==lst3[0]=="x" and lst1[2]=="-"):
        computer=3
    elif(lst1[0]==lst1[1]=="o" and lst1[2]=="-"):
        computer=3
    elif(lst1[0]==lst1[2]=="o" and lst1[1]=="-"):
        computer=2
    elif(lst1[1]==lst1[2]=="o" and lst1[0]=="-"):
        computer=1
    elif(lst2[0]==lst2[1]=="o" and lst2[2]=="-"):
        computer=6
    elif(lst2[0]==lst2[2]=="o" and lst2[1]=="-"):
        computer=5
    elif(lst2[1]==lst2[2]=="o" and lst2[0]=="-"):
        computer=4
    elif(lst3[0]==lst3[1]=="o" and lst3[2]=="-"):
        computer=9
    elif(lst3[0]==lst3[2]=="o" and lst3[1]=="-"):
        computer=8
    elif(lst3[1]==lst3[2]=="o" and lst3[0]=="-"):
        computer=7
    elif(lst1[0]==lst2[0]=="o" and lst3[0]=="-"):
        computer=7
    elif(lst1[0]==lst3[0]=="o" and lst2[0]=="-"):
        computer=4
    elif(lst2[0]==lst3[0]=="o" and lst1[0]=="-"):
        computer=1
    elif(lst1[1]==lst2[1]=="o" and lst3[1]=="-"):
        computer=8
    elif(lst1[1]==lst3[1]=="o" and lst2[1]=="-"):
        computer=5
    elif(lst2[1]==lst3[1]=="o" and lst1[1]=="-"):
        computer=2
    elif(lst1[2]==lst2[2]=="o" and lst3[2]=="-"):
        computer=9
    elif(lst1[2]==lst3[2]=="o" and lst2[2]=="-"):
        computer=6
    elif(lst2[2]==lst3[2]=="o" and lst1[2]=="-"):
        computer=3
    elif(lst1[0]==lst2[1]=="o" and lst3[2]=="-"):
        computer=9
    elif(lst1[0]==lst3[2]=="o" and lst2[1]=="-"):
        computer=5
    elif(lst2[1]==lst3[2]=="o" and lst1[0]=="-"):
        computer=1
    elif(lst1[2]==lst2[1]=="o" and lst3[0]=="-"):
        computer=7
    elif(lst1[2]==lst3[0]=="o" and lst2[1]=="-"):
        computer=5
    elif(lst2[1]==lst3[0]=="o" and lst1[2]=="-"):
        computer=3
    else:
        available=[i for i in range(1,10) if i not in lst]
        if available:
            computer=random.choice(available)
        else:
            computer=None
    return computer

def logic4():
    if(lst1[0]==lst1[1]=="o" and lst1[2]=="-"):
        computer=3
    elif(lst1[0]==lst1[2]=="o" and lst1[1]=="-"):
        computer=2
    elif(lst1[1]==lst1[2]=="o" and lst1[0]=="-"):
        computer=1
    elif(lst2[0]==lst2[1]=="o" and lst2[2]=="-"):
        computer=6
    elif(lst2[0]==lst2[2]=="o" and lst2[1]=="-"):
        computer=5
    elif(lst2[1]==lst2[2]=="o" and lst2[0]=="-"):
        computer=4
    elif(lst3[0]==lst3[1]=="o" and lst3[2]=="-"):
        computer=9
    elif(lst3[0]==lst3[2]=="o" and lst3[1]=="-"):
        computer=8
    elif(lst3[1]==lst3[2]=="o" and lst3[0]=="-"):
        computer=7
    elif(lst1[0]==lst2[0]=="o" and lst3[0]=="-"):
        computer=7
    elif(lst1[0]==lst3[0]=="o" and lst2[0]=="-"):
        computer=4
    elif(lst2[0]==lst3[0]=="o" and lst1[0]=="-"):
        computer=1
    elif(lst1[1]==lst2[1]=="o" and lst3[1]=="-"):
        computer=8
    elif(lst1[1]==lst3[1]=="o" and lst2[1]=="-"):
        computer=5
    elif(lst2[1]==lst3[1]=="o" and lst1[1]=="-"):
        computer=2
    elif(lst1[2]==lst2[2]=="o" and lst3[2]=="-"):
        computer=9
    elif(lst1[2]==lst3[2]=="o" and lst2[2]=="-"):
        computer=6
    elif(lst2[2]==lst3[2]=="o" and lst1[2]=="-"):
        computer=3
    elif(lst1[0]==lst2[1]=="o" and lst3[2]=="-"):
        computer=9
    elif(lst1[0]==lst3[2]=="o" and lst2[1]=="-"):
        computer=5
    elif(lst2[1]==lst3[2]=="o" and lst1[0]=="-"):
        computer=1
    elif(lst1[2]==lst2[1]=="o" and lst3[0]=="-"):
        computer=7
    elif(lst1[2]==lst3[0]=="o" and lst2[1]=="-"):
        computer=5
    elif(lst2[1]==lst3[0]=="o" and lst1[2]=="-"):
        computer=3
    elif(lst1[0]==lst1[1]=="x" and lst1[2]=="-"):
        computer=3
    elif(lst1[0]==lst1[2]=="x" and lst1[1]=="-"):
        computer=2
    elif(lst1[1]==lst1[2]=="x" and lst1[0]=="-"):
        computer=1
    elif(lst2[0]==lst2[1]=="x" and lst2[2]=="-"):
        computer=6
    elif(lst2[0]==lst2[2]=="x" and lst2[1]=="-"):
        computer=5
    elif(lst2[1]==lst2[2]=="x" and lst2[0]=="-"):
        computer=4
    elif(lst3[0]==lst3[1]=="x" and lst3[2]=="-"):
        computer=9
    elif(lst3[0]==lst3[2]=="x" and lst3[1]=="-"):
        computer=8
    elif(lst3[1]==lst3[2]=="x" and lst3[0]=="-"):
        computer=7
    elif(lst1[0]==lst2[0]=="x" and lst3[0]=="-"):
        computer=7
    elif(lst1[0]==lst3[0]=="x" and lst2[0]=="-"):
        computer=4
    elif(lst2[0]==lst3[0]=="x" and lst1[0]=="-"):
        computer=1
    elif(lst1[1]==lst2[1]=="x" and lst3[1]=="-"):
        computer=8
    elif(lst1[1]==lst3[1]=="x" and lst2[1]=="-"):
        computer=5
    elif(lst2[1]==lst3[1]=="x" and lst1[1]=="-"):
        computer=2
    elif(lst1[2]==lst2[2]=="x" and lst3[2]=="-"):
        computer=9
    elif(lst1[2]==lst3[2]=="x" and lst2[2]=="-"):
        computer=6
    elif(lst2[2]==lst3[2]=="x" and lst1[2]=="-"):
        computer=3
    elif(lst1[0]==lst2[1]=="x" and lst3[2]=="-"):
        computer=9
    elif(lst1[0]==lst3[2]=="x" and lst2[1]=="-"):
        computer=5
    elif(lst2[1]==lst3[2]=="x" and lst1[0]=="-"):
        computer=1
    elif(lst1[2]==lst2[1]=="x" and lst3[0]=="-"):
        computer=7
    elif(lst1[2]==lst3[0]=="x" and lst2[1]=="-"):
        computer=5
    elif(lst2[1]==lst3[0]=="x" and lst1[2]=="-"):
        computer=3
    else:
        available=[i for i in range(1,10) if i not in lst]
        if available:
            computer=random.choice(available)
        else:
            computer=None
    return computer

def logic5():
    if(choice1=="x"):
        choice2="o"
    elif(choice1=="o"):
        choice2="x"
    return choice2

def computer_logic():
    if(choice2=="x"):
        computer=logic3()
    elif(choice2=="o"):
        computer=logic4()
    return computer

while playing:
    print("choose either o or x")
    choice1=input("enter the symbol for 1st person :").lower()
    while True:
        if choice1!="o" and choice1!="x":
            print("invalid symbol")
            choice1=input("enter the symbol for 1st person :").lower()
            continue
        else:
            break

    found=False
    computer=0
    choose=input("enter c to play with computer/ p to play with friend :").lower()
    while True:
        if(choose!="c" and choose!="p"):
            print("choose either c or p")
            choose=input("enter c to play with computer/ p to play with friend :").lower()
            continue
        break

    if(choose=="c"):
        choice2=logic5()
        print("computer choose",choice2)
        while True:
            board()
            found,win=logic2()
            if(found):
                break

            while True:
                try:
                    index=int(input("enter the 2nd person's position from 1 to 9 :"))
                except ValueError:
                    print("invalid position")
                    continue
                if(index in lst or index<1 or index>9):
                    print("Invalid position")
                    continue
                break

            lst.append(index)
            lst1,lst2,lst3=logic1(index,choice=choice1)
            board()
            found,win=logic2()
            if(found):
                break
            
            computer=computer_logic()
            if computer is None:
                break
            index=computer
            print("computer choose",index)
            lst.append(index)
            lst1,lst2,lst3=logic1(index,choice=choice2)

        if(win=="x"):
            if(choice1=="x"):
                player_score+=1
            elif(choice2=="x"):
                computer_score+=1
        elif(win=="o"):
            if(choice1=="o"):
                player_score+=1
            elif(choice2=="o"):
                computer_score+=1

    elif(choose=="p"):
        choice2=logic5()
        print("2nd player choose",choice2)
        while True:
            board()
            found,win=logic2()
            if(found):
                break

            while True:
                try:
                    index=int(input("enter the 1st person's position from 1 to 9 :"))
                except ValueError:
                    print("invalid position")
                    continue
                if(index in lst or index<1 or index>9):
                    print("Invalid position")
                    continue
                break

            lst.append(index)
            lst1,lst2,lst3=logic1(index,choice=choice1)
            board()
            found,win=logic2()
            if(found):
                break

            while True:
                try:
                    index=int(input("enter the 2nd person's position from 1 to 9 :"))
                except ValueError:
                    print("invalid position")
                    continue
                if(index in lst or index<1 or index>9):
                    print("Invalid position")
                    continue
                break

            lst.append(index)
            lst1,lst2,lst3=logic1(index,choice=choice2)

        if(win=="x"):
            if(choice1=="x"):
                player1_score+=1
            elif(choice2=="x"):
                player2_score+=1
        elif(win=="o"):
            if(choice1=="o"):
                player1_score+=1
            elif(choice2=="o"):
                player2_score+=1

    print("Scoreboard :")
    if choose=="c":
        print("Score of 1st-player :",player_score)
        print("Score of computer :",computer_score)
    elif choose=="p":
        print("Score of 1st-player :",player1_score)
        print("Score of 2nd-player :",player2_score)

    ch=input("enter y to continue/ n to exit").lower()
    while True:
        if(ch!="y" and ch!="n"):
            print("choose either y or n")
            ch=input("enter y to continue/ n to exit").lower()
            continue
        break
    if(ch=="y"):
        lst1=["-","-","-"]
        lst2=["-","-","-"]
        lst3=["-","-","-"]
        lst=[]
        playing=True
        continue
    elif(ch=="n"):
        break
print("Thank u for playing")