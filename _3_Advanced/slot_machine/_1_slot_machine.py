import random

MAX_LINES = 3
MIN_BET = 1
MAX_BET = 100
ROWS = 3
COLS = 3

symbols = {
    "A":2, # for every wheel i.e every col,no:of @=2,#=4,$=6,%=8
    "B":4,
    "C":6,
    "D":8
}

symbols_values = {
    "A" : 5,
    "B" : 10,
    "C" :15,
    "D" :20
}

def check_winnings(matrix , lines , bet , values) :
    winnings = 0
    winning_lines = []
    for line in range(lines) :
        symbol = matrix[0][line] # getting first symbol of each row to check with other values
        for row in matrix :
            symbol_to_check = row[line]
            if symbol != symbol_to_check :
                break
            else :
                winnings += values[symbol]*bet
                winning_lines.append(line+1)
    return winnings , winning_lines

def get_slot_machine_spin(rows,cols,symbols) : # return a matrix
    all_symbols = []
    for symbol,symbol_count in symbols.items() :
        for i in range(symbol_count) :
            all_symbols.append(symbol)
    # print(all_symbols)

    matrix = []
    for i in range(cols) :
        row = []
        current_symbols = all_symbols[:] #copy the elements but dont effect the original list
        # current_symbols = all_symbols #copy the elements but effect the original list
        for j in range(rows) :
            value = random.choice(current_symbols)
            row.append(value)
            current_symbols.remove(value)
        matrix.append(row)
    
    return matrix

def print_slot_machine(matrix) : # accepts matrix
    for i in range(3):
        for j in range(3):
            if j != 2 :
                print(matrix[i][j] , end = " | ")
            else :
                print(matrix[i][j],end = "")
        print()

def deposit() :
    while True :
        amount = input("How much would you like to deposit ? $ " )
        if amount.lstrip("-").isdigit() : # lstrip is used to check negative numbers
            amount = int(amount)
            if amount > 0 :
                break
            else :
                print("Amount must be greater than zero.")
        else :
            print("Please enter a number")

    return amount

def get_number_of_lines() :
    while True :
        lines = input("Enter the number of lines to bet on (1 - " + str(MAX_LINES) + ")? " )
        if lines.isdigit() :
            lines = int(lines)
            if lines >=1 and lines <= MAX_LINES:
                break
            else :
                print("Enter valid number of lines.")
        else :
            print("Please enter a number")
    return lines

def get_bet() :
    while True :
        bet_amount = input("How much would you like to bet on each line ? $ " )
        if bet_amount.lstrip("-").isdigit() : # lstrip is used to check negative numbers
            bet_amount = int(bet_amount)
            if bet_amount > 0 :
                break
            else :
                print(f"Bet Amount must be between {MIN_BET} AND {MAX_BET}.")
        else :
            print("Please enter a number")

    return bet_amount

def spin(balance) :
    lines = get_number_of_lines()
    while True :
        bet_on_each_line = get_bet()
        total_bet = lines * bet_on_each_line
        if total_bet > balance :
            print(f'your current balance is {balance} and you dont have the enough to bet amount')
        else :
            break
       
    print(f'you are betting {bet_on_each_line} on {lines} lines.Total bet is {total_bet}')

    slots = get_slot_machine_spin(ROWS,COLS,symbols) 
    print_slot_machine(slots)
    winnings , winning_lines = check_winnings(slots,lines,bet_on_each_line,symbols_values)
    print(f'you won ${winnings}')
    print("you won on lines : " , *winning_lines)
    return winnings - total_bet 

def main() :
    balance = deposit()
    while True :
        print(f"current balance : ${balance}")
        answer = input("Press Enter to play (q to quit). ")
        if answer.lower == 'q' :
            break
        else :
            balance = balance + spin(balance)
    print(f'you left with ${balance}')

main()
