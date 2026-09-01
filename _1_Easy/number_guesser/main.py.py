import random #random library is used to import random numbers (this library is installed default)
# r=random.randrange(-1,11) #randrange is used to generate random numbers
# r=random.randint(-10,11) #randint is also used to generate random integers

end_number=input("Enter end number upto where you to end :")

if end_number.isdigit():
    end_number=int(end_number)
    if end_number<=0:
        print("Enter a number larger than 0 next time :")
        quit()
else:
    print("Enter a number next time.")
    quit()

random_number=random.randint(0,end_number)
guess_count=0
while True:
    guess_count+=1
    number_guess=input("Guess a number :")
    if number_guess.isdigit():
        number_guess=int(number_guess)
    else:
        print("Enter a number next time.")
        continue

    if number_guess == random_number:
        print("you got it correct:)")
        break
    else:
        print("you got it wrong :(")
        if number_guess > random_number:
            print("You are above the number.")
        else:
            print("You are below the number.")

print("random number is ", random_number," and you got it in ",guess_count,"guesses.") 