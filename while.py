i = 1
while i <= 10:
    print(i * '*')
    i = i+1


names = []
name = ""
while name.lower() != "exit":
    name = input("What is your name, key in exit anytime you feel like exiting the loop: ")
    names.append(name)
    print(name)
print(names)
