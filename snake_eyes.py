import random 
def roll_dice():
    roll = random.randint(1, 6)
    return roll

roll_1 = roll_dice()
roll_2 = roll_dice()
roll_count = 0

while roll_1 != 1 or roll_2 != 1:
    print(f"You rolled a {roll_1} and a {roll_2}.")
    roll_1 = roll_dice()
    roll_2 = roll_dice()
    roll_count += 1
    
print(f'You rolled snake eyes!')
print(f'It took {roll_count} rolls to get snake eyes.')