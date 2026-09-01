import random
user_wins=0
computer_wins=0
equal_wins=0

options=["rock","paper","scissor"]
while True:
    user_input=input("Enter Rock/paper/scissor or q for quit :").lower()
    if user_input == "q":
        print("You are interested to Quit.")
        break
    if user_input not in options:
        print("Enter a suitable input :(")
        continue

    random_number=random.randint(0,2)
#rock=0,paper=1,scissor2
    computer_pick=options[random_number]
    # print("computer pick is",computer_pick + ".")
    print(f'computer pick is {computer_pick}.')

    if user_input == "rock" and computer_pick == "scissor":
        print("user wins :)")
        user_wins+=1
    elif user_input == "paper" and computer_pick =="rock":
        print("user wins :)")
        user_wins+=1
    elif user_input == "scissor" and computer_pick == "paper":
        print("user wins :)")
        user_wins+=1
    elif user_input == computer_pick:
        print("Both Entered same.pls continue next :)")
        equal_wins+=1
    else:
        print("computer wins i.e you lost :(")
        computer_wins+=1

print("you won",user_wins,"times.")
print("computer won",computer_wins,"times.")
print("Equal wins are",equal_wins,"times.")
print("Good Byeee!")
        