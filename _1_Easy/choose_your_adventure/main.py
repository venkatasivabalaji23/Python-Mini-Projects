name=input("Enter your name :")
print("Welcome to This Adventure",name)

answer=input("You are on a dirt road,it come to an end.Now you can go left or right.(Enter left/right)").lower()

if answer == "left":
    question1=input("You came to a river.Now you can walk around or swim across.(Enter swim/walk)").lower()
    if question1 == "swim":
        print("You swam across and you eaten by crocodile.You lost")
    elif question1 =="walk":
        print("You walked many miles,ran out of water and you lost the run.")
    else:
        print("Enter a valid option and you lose.")

elif answer == "right":
    question2=input("You come to a bridge and it looks wobbly.Do you want to (go back/cross)").lower()
    if question2 =="back":
        print("you go back and lost game.")
    elif question2 =="cross":
        sub_question1=input("you cross the bridge and saw a stranger.do you meet(yes/no)").lower()
        if sub_question1 == "yes":
            print("you talked to a stranger and he gave you gold.You won")
        elif sub_question1 == "no":
            print("you ignore the stranger,they are offened and you lost.")
        else:
            print("Enter a valid option and you lost.")
    else:
        print("Enter a valid option and you lose.")
else:
    print("Enter a valid option and you lose.")

print("Thanks for playing this Adventure",name)