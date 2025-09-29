import random
randomint=random.randint(1,10)
nequal=True
guesshis=[]
print("Guess a random number between 1 and 10")
while nequal:
    x=input("Guess: ")
    if x!=randomint:
        guesshis+=[x]
        print("try again")
    elif x==randomint:
        nequal=False
        print ("congrat you are correct")
        print(f"{[x]}")