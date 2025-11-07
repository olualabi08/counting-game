import random
cash = 100

mylist=["🍒", "🔔", "🍋", "🍊", "⭐", "💀"]

on = input("turn fruit machine on?")
while on=="yes" and cash >20:
    play = input("play fruit machine")
    if play =="yes" and cash > 20:
        cash=cash-20
        s1=random.choice(mylist)
        s2=random.choice(mylist)
        s3=random.choice(mylist)
        print("you pulled", s1, s2, s3)
        if s1 == s2 == s3 and s1== "💀" and s2 == "💀" and s3 == "💀":
            cash = cash - cash
            print("You lose all your money!")
        #elif (s1 == s2 or s1 == s3 or s2 == s3) and (s1 or s2 == "💀") and (s2  or s3 == "💀") and (s3 or s1 == "💀"):
            #cash = cash - 100
            #print("You lose 100")
            #print("you have" , cash, "left")    
        elif s1 == s2 == s3 and s1== "🔔" and s2 == "🔔" and s3 == "🔔":
            cash = cash + 100
            print("you win 500!")
            print("you have" , cash, "left")
        elif s1 == s2 == s3:
            cash = cash + 100
            print("you win 100!")
            print("you have" , cash, "left")
        elif s1 == s2 or s1 == s3 or s2 == s3:
            cash = cash + 50
            print("you win 50!")
            print("you have" , cash, "left")
        else:
            if cash < 0:
                print("you have no money left")
            else:
                print("you have" , cash, "left")
                

           
print("end game")