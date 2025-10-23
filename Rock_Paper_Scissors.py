import random

options = ["rock", "paper", "scissors"]
computer = random.choice(options)
player = input("Enter rock, paper, or scissors: ").lower()

if player == computer:
    print("Draw 🤝")
elif (player == "rock" and computer == "scissors") or \
     (player == "paper" and computer == "rock") or \
     (player == "scissors" and computer == "paper"):
    print(f"You win! 🏆 Computer chose {computer}")
else:
    print(f"You lose! 💀 Computer chose {computer}")
