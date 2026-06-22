import random
secret_number = random.randint(1, 100)

while True:
    guess = int(input("Enter your guess (1-100): "))

    if guess == secret_number:
        print("Congratulations! You guessed the number.")
        break
    elif guess < secret_number:
        print("Too Low! Try Again.")
    else:
        print("Too High! Try Again.")