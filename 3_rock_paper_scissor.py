import random

user_win=0
comp_win=0

while True:
    user_input=input("type rock/paper/scissor or Q to quit ").lower()
    if user_input=="q":
        break
 
    options= ["rock", "paper", "scissor"]

    if user_input not in options:
        print("please enter the valid value")
        continue

    random_number=random.randint(0,2)
    # rock=0   paper=1   scissor=2
    computer_pick=options[random_number]
    print(f"Computer picked: {computer_pick}")

    if user_input=="rock" and computer_pick=="scissor":
        print("You won!")
        user_win+=1
        
    elif user_input=="paper" and computer_pick=="rock":
        print("You won!")
        user_win+=1

    elif user_input=="scissor" and computer_pick=="paper":
        print("You Won!")
        user_win+=1

    elif user_input==computer_pick:
        print("It's Draw")

    else:
       print("Computer Won!")
       comp_win+=1

print(f'you won for {user_win} times out of { comp_win+user_win}')
print(f"Computer won for {comp_win} times out of { comp_win+user_win}")
print("Goodbye")

