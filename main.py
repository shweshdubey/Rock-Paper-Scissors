import random

user_wins = 0
computer_wins = 0

options = ["rock", "paper", "scissors"]

emoji = {
    "rock": "Rock 🪨",
    "paper": "Paper 📄",
    "scissors": "Scissors ✂️"
}

while True:
    user_input = input("Type rock/paper/scissors or Q to Quit: ").lower()

    if user_input == "q":
        break

    if user_input not in options:
        print("Invalid choice! Please try again.")
        continue

    random_number = random.randint(0, 2)

    # Rock: 0, Paper: 1, Scissors: 2
    computer_pick = options[random_number]

    print("Computer picked", emoji[computer_pick])

    if user_input == "rock" and computer_pick == "scissors":
        print("You won! 🎉")
        user_wins += 1

    elif user_input == "paper" and computer_pick == "rock":
        print("You won! 🎉")
        user_wins += 1

    elif user_input == "scissors" and computer_pick == "paper":
        print("You won! 🎉")
        user_wins += 1

    elif user_input == computer_pick:
        print("DRAW! 🤝")

    else:
        print("You lost! 😢")
        computer_wins += 1

print("You won", user_wins, "times. 🏆")
print("The computer won", computer_wins, "times. 🤖")
print("That's all, bye-bye! 👋")