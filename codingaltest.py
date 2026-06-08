random = int(input("Enter a number between 1 and 50: "))
hearts = 5 
while hearts > 0:
    guess = int(input("Enter your guess: "))
    if guess == random:
        print("Congratulations! You guessed the number.")
        break
    elif guess < random:
        print("Ice cold! Try again.")
    else:
        print("Hot! Try again.")
    hearts -= 1

if hearts == 0:
    print(f"Game over! The number was {random}.")