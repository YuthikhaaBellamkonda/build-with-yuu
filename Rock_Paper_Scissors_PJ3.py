import random
print("Let's play Rock, Paper, Scissors!")

def rock_paper_scissors():
    Random = random.randint(1, 3)
    Choice = input("Enter your choice (rock, paper, or scissors): ").lower()
    Wins = 0
    if Choice == "rock":
        if Random == 1:
            print("It's a tie! You both chose rock.")
        elif Random == 2:
            print("You lose! The computer chose paper.")
        else:
            print("You win! The computer chose scissors.")
            Wins += 1
    elif Choice == "paper":
        if Random == 1:
            print("You win! The computer chose rock.")
            Wins += 1
        elif Random == 2:
            print("It's a tie! You both chose paper.")
        else:
            print("You lose! The computer chose scissors.")
    elif Choice == "scissors":
        if Random == 1:
            print("You lose! The computer chose rock.")
        elif Random == 2:
            print("You win! The computer chose paper.")
            Wins += 1
        else:
            print("It's a tie! You both chose scissors.")
    else:
        print("Invalid choice. Please enter rock, paper, or scissors.")
    return Wins

Wins = rock_paper_scissors()
play_again = "yes"
while play_again == "yes":
    print("Try Again? (yes or no): ")
    play_again = input().lower()
    if play_again == "yes":
        Wins += rock_paper_scissors()
    else:
        print("Thanks for playing!")
        print(f"You won {Wins} times!")