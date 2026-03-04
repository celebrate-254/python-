
while True:
    name = input("Key in your names, Enter 'Exit' to quite: ")

    if name.lower() == "exit":
        print("Program terminated")
        break

    print(f"Hello, {name}\n")