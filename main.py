import random
rock_ascii = """
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""
paper_ascii= """
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
"""
scissors_ascii= """
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""

print("Welcome to the rock, paper, scissors game:")

confirm = input("press enter to confirm or type help for the rule".lower())


if confirm == "help":
    print("""
        *** RULES ***
        1) You choose and the computer choose
        2) Rock smashes Scissors -> Rock wins
        3) Scissors cut Paper -> Scissors win
        4) Paper covers Rock -> Paper wins
    """)

while True:
    user_choice = input("\nEnter your choice (rock, paper, scissors) or type 'exit' to quit: ").lower()

    if user_choice == "exit":
        print("Thanks for playing! Goodbye 👋")
        break 

    if user_choice not in ["rock", "paper", "scissors"]:
        print("Invalid choice. Please try again.")
        continue

    if user_choice == "rock":
        print(f"\nYou chose:\n{rock_ascii}")
    elif user_choice == "paper":
        print(f"\nYou chose:\n{paper_ascii}")
    else:
        print(f"\nYou chose:\n{scissors_ascii}")

    computer_choice = random.choice(["rock", "paper", "scissors"])
    print(f"\nComputer chose: {computer_choice}")

    if computer_choice == "rock":
        print(rock_ascii)
    elif computer_choice == "paper":
        print(paper_ascii)
    else:
        print(scissors_ascii)

    if user_choice == computer_choice:
        print("It's a tie!")
    elif (
        (user_choice == "rock" and computer_choice == "scissors")
        or (user_choice == "paper" and computer_choice == "rock")
        or (user_choice == "scissors" and computer_choice == "paper")
    ):
        print(f"You win! 🎉 {user_choice} beats {computer_choice}")
    else:
        print(f"You lose! 💻 {computer_choice} beats {user_choice}")
        