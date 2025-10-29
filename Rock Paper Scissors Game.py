import random

#starting points
user_points = 0
computer_points = 0
round_number = 1
playing = True

while playing:
    print(f"Round {round_number}")
    # user's hand
    while True:
        user = input("Rock, paper or scissors? ").upper()
        hand = ["ROCK", "PAPER", "SCISSORS"]
        if user in hand:
            break

        else:
            print("Wrong Input! Please try again.")

    computer = random.choice(hand)
    Lose = "You lose!"
    Win = "You win!"

    if user.upper() == computer.upper():
            print("Try Again!")
    elif user == "ROCK" and computer == "SCISSORS":
            print(Win)
            user_points += 1
    elif user == "PAPER" and computer == "SCISSORS":
            print(Lose)
            computer_points += 1
    elif user == "SCISSORS" and computer == "ROCK":
            print(Lose)
            computer_points += 1
    elif user == "SCISSORS" and computer == "PAPER":
            print(Win)
            user_points += 1
    elif user == "ROCK" and computer == "PAPER":
            print(Lose)
            computer_points += 1
    elif user == "PAPER" and computer == "ROCK":
            print(Win)
            user_points += 1
    while True:
        play_again = input("Do you want to play again? (yes/no) ").lower()
        round_number += 1
        if play_again == "yes":
            break
        elif play_again == "no":
            playing = False
            break
        else:
            print("Wrong Input! Please try again.")



final_points = f"USER: {user_points}/ COMPUTER:{computer_points}"
print(f"Here are the scores: {final_points} ")

