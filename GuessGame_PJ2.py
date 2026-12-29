import random
print("Welcome to the Guessing Game!")

def guessing_game():
    print("Can you guess a number between 1 and 1000. Can you guess what it is?")
    number = int(random.randint(0, 1000))
    guess = 0
    count = 1
    while guess != number:
        guess = int(input("Enter your guess: "))
        if guess < number:
            print("Your guess is too low. Try again!")
            count += 1
                
        else:
            print("Your guess is too high. Try again!")
            count += 1
    print(f"You guessed the number in {count} tries. The number was {number}.")


def computer_guessing_game():
    print("Now it's the computer's turn to guess your number!")
    low = 1
    high = 1000
    count = 1
    input("Think of a number between 1 and 1000 and press Enter when you're ready.")
    while True:
        guess = (low + high) // 2
        response = input(f"Is your number {guess}? (Enter 'h' for higher, 'l' for lower, or 'c' for correct): ")
        if response == 'c':
            print(f"The computer guessed your number in {count} tries!")
            break
        elif response == 'h':
            low = guess + 1
            count += 1
        elif response == 'l':
            high = guess - 1
            count += 1
        else:
            print("Invalid input. Please enter 'h', 'l', or 'c'.")


print("Would you like to play the guessing game or have the computer guess your number?")
print("Enter '1' to play the guessing game")
print("Enter '2' for the computer to guess")
choice = int(input("Enter your choice (1 or 2): "))

if choice == 1:
    guessing_game()
elif choice == 2:
    computer_guessing_game()
else:
    print("Invalid choice. Please enter '1' or '2'.")