people = ["Alice", "Bob", "Charlie"]
for person in people:
    print(person)

    # while
while True:
    user_input = input("Enter 'exit' to quit: ")
    if user_input.lower() == "exit":
        break
    else:
        print(f"You entered: {user_input}")