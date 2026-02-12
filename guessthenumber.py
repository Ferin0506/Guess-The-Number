import random 
playing=True
number= str(random.randint(10,20)) #random built in function

print("I will generate a number form 10-20 and you have to try and guess it")
print("The game neds when you guess correctly")
#iterate loop till condition is true
while playing:
    guess= input("Give me your best guess! \n")
    if number==guess:
        print("You win the game")
        print("The number was",number)
        break 

    else:
        print("Your guess is wrong, try again")
