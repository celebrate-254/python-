try:
    weight = int(input("Weight: "))
    unit = input("(L)bs or (K)g: ")

    if unit.upper() == "L":
        calculated = weight/ (20/9)
        print(f"You are {calculated} Pounds")

    elif unit.upper() == "K":
        calculate = weight * (20/9)
        print(f"You are {calculate} Kgs")

    else:
        print("Enter either 'L' or 'K', meaning kgs or pounds")
except(ValueError):
    print("Kindly input a positive integer")
    