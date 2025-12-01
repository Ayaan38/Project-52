import random
options = ["rock", "paper", "scissors"]
print("Rock Paper Scissors")
while True:
    user = input("Your move [rock/paper/scissors]")
    if user not in options:
        print("Invalid entry try again.\n")
        continue
    comp = random.choice(options)
    print(f"You: {user}  —  Computer: {comp}")
    if user == comp:
        print("Result: Tie\n")
    elif (user == "rock" and comp == "scissors") \
         or (user == "scissors" and comp == "paper") \
         or (user == "paper" and comp == "rock"):
        print("Result: You win!\n")
    else:
        print("Result: Computer wins\n")