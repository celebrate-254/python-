
Characters = []

while True:
    name = input("Enter your first name, Key in 'exit' to quite: ")

    Characters.append(name)

    if name.lower() == "exit":
        print("Program terminated")
        break

    print(Characters, "\n")


    