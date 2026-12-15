from random import randint

dice = int(input("How many dice do you want to roll? "))
sides = int(input("How many sides does each die have? "))

while True:
    for i in range (dice):
     print (randint(1,sides))
     print ()
    again =  input('Would you like to roll again? If no type q')
    if again == 'q':
        break
    else:
        continue
    