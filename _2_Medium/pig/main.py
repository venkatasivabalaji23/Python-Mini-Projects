import random
def roll_dice():
    min_value = 0
    max_value = 6

    dice_number = random.randint(min_value,max_value)

    return dice_number

'''value = roll_dice()
print(value)'''

while True:
    no_of_players = input("Enter number of no_of_players(2-5) : ")
    if no_of_players.isdigit():
        no_of_players = int(no_of_players)
        if no_of_players >=1 and no_of_players <=4 :
            break
        else :
            print("Enter a number between 2 and 4 :)")
    else :
        print("Invalid try again")


# loop has to run till any one player has reached max score
max_score = int(input("Enter max score : "))


# this is for one player
'''player_scores = [0]
while player_scores[0] <= max_score :
    current_score = 0 
    while True :
        should_roll = input("would you like to roll (y) ?")
        if should_roll.lower() != 'y' :
            break

        value = roll_dice()

        if value == 0 :
            current_score = 0 
            print("you rolled a 0 and your turn is done ")
            break
        else :
            current_score = current_score + value
            print("you rolled a ",value)
            print("current score :" , current_score)
    player_scores[0] += current_score
    print('total ',player_scores[0]) '''


# for multiple players
player_scores = [0 for _ in range(no_of_players)] # _ is used when an iterator is not used for iterating
# here 0 is assigned as default value
while max(player_scores) <= max_score :
    for player_id in range(no_of_players) :
        print(f'\nplayer {player_id+1} turn has just started :)')
        print(f'your total score is {player_scores[player_id]}')
        current_score = 0 
        while True :
            should_roll = input("would you like to roll (y) ?")
            if should_roll.lower() != 'y' :
                break

            value = roll_dice()

            if value == 0 :
                current_score = 0 
                print("you rolled a 0 and your turn is done ")
                break
            else :
                current_score = current_score + value
                print("you rolled a ",value)
                print("current score :" , current_score)
        player_scores[player_id] += current_score
        print(f'total score of player{player_id+1} is {player_scores[player_id]}')


max_score = max(player_scores)
winner_id = player_scores.index(max_score) # gives the index of the max score value

print(f'winner is : player{winner_id +1} with a score of {player_scores[winner_id]}')