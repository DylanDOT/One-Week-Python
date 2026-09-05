from random import randint

rock = """
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)"""

paper = """
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
"""

scissors = """
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""
# Pick a random number from 1 to 3
num = randint(1,3)

# Turn that random number into the computer's RPS move

if num == 1:
    cpu = 'rock'
elif num == 2:
    cpu = 'paper'
elif num == 3:
    cpu = 'scissors'

# Ask a user to enter their move

p1 = input('Enter your move: ')
p1 = p1.lower()

# Print the rock, paper, or scissors ASCII art that corresponds to the player's move

if p1 == 'rock':
    print('''Your move:'''
          , rock)
elif p1 == 'paper':
    print('''Your move:
          ''',paper)
elif p1 =='scissors':
    print('''Your move:
          ''',scissors)

# Print the rock, paper, or scissors ASCII art that corresponds to the computer's move

if cpu == 'rock':
    print(rock)
elif cpu == 'paper':
    print(paper)
elif cpu == 'scissors':
    print(scissors)

# Figure out who wins and print the result!

if p1 == cpu:
    print(f'{p1} and {cpu} tie!')
elif p1 == 'rock' and cpu == 'paper':
    print(f'{p1} beats {cpu}')
elif p1 == 'paper' and cpu == 'scissors':
    print(f'{p1} beats {cpu}')
elif p1 == 'scissors' and cpu == 'rock':
    print(f'{p1} beats {cpu}')
elif p1 == 'rock' and cpu == 'scissors':
    print(f'{p1} loses to {cpu}')
elif p1 == 'paper' and cpu == 'rock':
    print(f'{p1} loses to {cpu}')
elif p1 == 'scissors' and cpu == 'paper':
    print(f'{p1} loses to {cpu}')
else:
    print(f'ERROR: Unknown')
