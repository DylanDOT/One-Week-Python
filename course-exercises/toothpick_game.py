print ('Welcome to the game!')

player_1 = input('Enter Player 1 Name:')
player_2 = input('Enter Player 2 Name:')

toothpicks = 13
Game = True
current_player = player_1

while Game == True:
    print(' | '* toothpicks)
    take = int(input(f'How many do you take {current_player}?'))
    valid_choices = [1, 2, 3]
    while take not in valid_choices:
        take = int(input(f'Try Again!'))
    toothpicks = toothpicks - take
    if toothpicks <= 0:
        print(f'{current_player} Wins!')
        break
    if current_player == player_1:
        current_player = player_2
    else:
        current_player = player_1
    