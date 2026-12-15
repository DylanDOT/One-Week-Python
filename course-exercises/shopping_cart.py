print ('''WELCOME TO OUR USELESS STORE!
*****************************''')

item = input('What item are you purchasing? ')

price = input(f'What is the price of {item}? ')

quantity = input(f'How many of {item} are you buying? ')

print ()
print (f'Added {quantity} {item}(s) to shopping cart.')
print (f'Subtotal:£{int(quantity)*float(price)}')