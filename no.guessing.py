import random
randomint=random.randint(1,10)
nequal=True
guesshis=[]
x=0
print("Guess a random number between 1 and 10")
while nequal:
    x=int(input("Guess: "))
    if x!=randomint:
        guesshis+=[x]
        print("try again")
        if x<randomint:
            print("your guess is less than the correct number")
        elif x>randomint:
            print("your guess is greater than the correct number")
        
        print(f"your guess history so far: {guesshis}")
    elif x==randomint:
        nequal=False
        guesshis+=[x]
        print (f"congrats, the number {randomint} is correct")
        #print(f"your guess history: {guesshis}")
        for guess in range(1):
            print(f"your guess history: {guesshis}")
#it workssssss