print("Welcome to my computer Quiz!")
playing=input("Do you want to play(yes/no)? ").lower()
score=0
if playing != "yes":
    quit()
print("Okay lets play :)")

answer=input("1)What does CPU stands for? ")
if answer.lower() == "central processing unit":
    print("Correct!")
    score+=1
else:
    print("Incorrect!")

answer=input("2)What does GPU stands for? ")
if answer.lower() == "graphics processing unit":
    print("Correct!")
    score+=1
else:
    print("Incorrect!")

answer=input("3)What does RAM stands for? ")
if answer.lower() == "random access memory":
    print("Correct!")
    score+=1
else:
    print("Incorrect!")

answer=input("4)What does ROM stands for? ")
if answer.lower() == "read only memory":
    print("Correct!")
    score+=1
else:
    print("Incorrect!")

answer=input("5)What does PSU stands for? ")
if answer.lower() == "power supply unit":
    print("Correct!")
    score+=1
else:
    print("Incorrect!")

print("you got " + str(score) + "questions correct")
print("you got " + str((score/5)*100) + "%")