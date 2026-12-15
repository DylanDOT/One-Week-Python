print ('''  _____         _           
 |_   _|__   __| | ___  ___ 
   | |/ _ \ / _` |/ _ \/ __|
   | | (_) | (_| | (_) \__ \\
   |_|\___/ \__,_|\___/|___/''')

run = True
todos = []
completed = []

while run:
    print('''***********************************
Enter a command. Type 'h' for help: ''')
    command = input('>')
    if command == 'q':
        run = False
    elif command == 'h':
        print('''TODO LIST HELP
Type 'q' to quit
To add a todo to the list, type it and hit enter
To complete a todo enter its number''')
    elif command.isdigit():
        index = int(command) - 1
        if 0 <= index < len(todos):
            completed.append(todos[index])
            del todos[index]
        else:
            print("Invalid number")
        print("Your todos:")
        for index, todo in enumerate(todos, start=1):
            print(f"{index}) {todo}")
    else:
        todos.append(command)
        print("Your todos:")
        for index, todo in enumerate(todos, start=1):
            print(f"{index}) {todo}")

print (f"You completed {len(completed)} todos")
print(f"Your completed todos:{completed}")

