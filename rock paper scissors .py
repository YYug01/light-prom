import random

# List of choices
choices = ["rock", "paper", "scissors"]

print("🎮 Welcome to Rock Paper Scissors Game!")

while True:
    # User input
    user = input("\nEnter rock, paper, or scissors: ").lower()
    

    # Check valid input
    if user not in choices:
        print("❌ Invalid choice! Try again.")
        continue

    # Computer choice
    computer = random.choice(choices)

    print(f"🧑 You chose: {user}")
    print(f"💻 Computer chose: {computer}")

    # Game logic
    if user == computer:
        print("🤝 It's a tie!")

    elif (
        (user == "rock" and computer == "scissors") or
        (user == "paper" and computer == "rock") or
        (user == "scissors" and computer == "paper")
    ):
        print("🎉 You win!")

    else:
        print("😢 Computer wins!")

    # Play again option
    again = input("\nDo you want to play again? (yes/no): ").lower()

    if again != "yes":
        print("👋 Thanks for playing!")
        break