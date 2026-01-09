import random
def number_guessing_game():
    number = random.randint(1,100)
    attempents = 0 

    print("👋 welcome to number_guessing_game")
    print("---GUESS A NUMBER BETWEEN 1 TO 100")
    
    while True:
        guess = int(input("Enter a number:"))
        attempents += 1
        if guess > number:
            print("SORRY YOUR SELECTED NUMBRER IS LARGER")
        
        elif guess < number:
            print("SORRY YOUR SELECTED NUMBER IS SMALLER")
        else :
            print("🎉 conratulations you won")
            break
        

number_guessing_game()
    









