beer = 100
while beer > 1:
    print(beer, "bottles of beer on the wall,", beer, "bottles of beer.")
    beer = beer - 1
    print("Take one down, pass it around,", beer, "bottles of beer on the wall.")

print("1 bottle of beer on the wall, 1 bottle of beer.")
print("Take one down, pass it around, no more bottles of beer on the wall.")

#For loop version of the above code

beer = 100

for i in range(beer, 1, -1):
    print(i, "bottles of beer on the wall, ", i, "bottles of beer.")
    i = i - 1
    print("Take one down, pass it around, ", i, "bottles of beer on the wall.")