import random

print("🎮 Welcome to Rock 🪨 Paper 📄 Scissors ✂️ Game!")
print("👉 Choices: rock 🪨, paper 📄, scissors ✂️")

# User input
user_choice = input("Enter your choice: ").lower()

# Computer choice
choices = ["rock", "paper", "scissors"]
computer_choice = random.choice(choices)

# Emoji mapping
emoji = {
    "rock": "🪨",
    "paper": "📄",
    "scissors": "✂️"
}

print(f"\n👤 You chose: {user_choice} {emoji.get(user_choice, '')}")
print(f"💻 Computer chose: {computer_choice} {emoji[computer_choice]}")

# Game logic
if user_choice == computer_choice:
    print("🤝 It's a Tie!")
elif user_choice == "rock":
    if computer_choice == "scissors":
        print("🎉 You Win! 🪨 beats ✂️")
    else:
        print("😢 You Lose! 📄 beats 🪨")
elif user_choice == "paper":
    if computer_choice == "rock":
        print("🎉 You Win! 📄 beats 🪨")
    else:
        print("😢 You Lose! ✂️ beats 📄")
elif user_choice == "scissors":
    if computer_choice == "paper":
        print("🎉 You Win! ✂️ beats 📄")
    else:
        print("😢 You Lose! 🪨 beats ✂️")
else:
    print("❌ Invalid choice! Please choose rock, paper, or scissors.")