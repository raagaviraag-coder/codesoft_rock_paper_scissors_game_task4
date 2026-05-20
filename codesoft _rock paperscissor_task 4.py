import random

choices = ["rock", "paper", "scissors"]

def get_computer_choice():
    return random.choice(choices)

def determine_winner(user, computer):
    if user == computer:
        return "tie"
    elif (user == "rock" and computer == "scissors") or \
         (user == "scissors" and computer == "paper") or \
         (user == "paper" and computer == "rock"):
        return "user"
    else:
        return "computer"

def play_game():
    user_score = 0
    computer_score = 0

    print("=== Rock Paper Scissors Game ===")
    print("Type 'rock', 'paper', or 'scissors' to play.\n")

    while True:
        user_choice = input("Your choice: ").lower()

        if user_choice not in choices:
            print("Invalid choice! Try again.\n")
            continue

        computer_choice = get_computer_choice()

        print(f"\nYou chose: {user_choice}")
        print(f"Computer chose: {computer_choice}")

        result = determine_winner(user_choice, computer_choice)

        if result == "tie":
            print("It's a tie!")
        elif result == "user":
            print("You win!")
            user_score += 1
        else:
            print("Computer wins!")
            computer_score += 1

        print(f"\nScore -> You: {user_score} | Computer: {computer_score}\n")

        # Ask to play again
        play_again = input("Play again? (yes/no): ").lower()
        if play_again != "yes":
            print("\nThanks for playing!")
            break

# Run the game
if __name__ == "__main__":
    play_game()
