started = False
while True:
    command = input("> ")

    if command.lower() == "help":
        print("start - to start the car \nstop - to stop the car \nquit - to exit")
        """print("stop - to stop the car")
        print("quit - to exit")"""

    elif command.lower() == "start":
        if started:
            print("Car is already started!")
        else:
            started = True
            print("Car started...")

    elif command.lower() == "stop":
        if not started:
            print("Car is already stopped!")
        else:
            started = False
            print("Car stopped.")

    elif command.lower() == "quit":
        break

    else:
        print("Sorry, i don't understand")