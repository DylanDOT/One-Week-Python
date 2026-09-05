average = 12

name_1 = input('What is your first name? ')
name_2 = input('What is your last name? ')

first = len(name_1)
last = len(name_2)

full = first + last

if full == average:
    print(f'{name_1} {name_2} is the average length for a name!')
elif full > average:
    print(f'{name_1} {name_2} is longer than the average length for a name!')
elif full < average:
    print(f'{name_1} {name_2} is shorter than the average length for a name!')
else:
    print(f'{name_1} {name_2} is invalid length')