import random
import time
OPERATORS = ["+", "-" , "*" , "//"]

MIN_VALUE = 2
MAX_VALUE = 15
TOTAL_PROBLEMS = 4

def generate_problem() :
    left_operand = random.randint(MIN_VALUE,MAX_VALUE)
    right_operand = random.randint(MIN_VALUE,MAX_VALUE)
    operator = random.choice(OPERATORS)

    expression = str(left_operand) + " " + operator + " " + str(right_operand)
    answer = eval(expression)
    return expression ,answer

input("Press ENTER to Start!")
print(20 * "--")
# start_time = time.asctime()
# print("start time :" ,start_time)
start_time = time.time() #used to subtract with end time and get total time required for ansrering
wrong = 0 
for i in range(TOTAL_PROBLEMS) :
    expression , answer = generate_problem()
    # print(f'{expression} = {answer}')
    while True :
        answer_guess = input("problem #" + str(i+1) + ": " + expression + " = ") # guesed answer of the is stored in this varaible
        if answer_guess == str(answer) :
            break
        else :
            print("You entered wrong answer.Please enter correct answer:)")
            wrong +=1


# end_time = time.asctime()
# print("End time :" , end_time)
end_time = time.time()
total_time = end_time - start_time

print(f'Total {wrong} wrong guesses')
print(20 * "--")
print("Nice Work! You have finished in ",total_time ,"seconds")