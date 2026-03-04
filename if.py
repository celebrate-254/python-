weight = int(input("Weight: "))

unit = input("(K)g or (L)bs: ")

if unit.upper() == ( "L" ):
    print("Weight in Kgs ", weight / (20/9))

elif unit.upper() == ( "K" ):
    print("Weight in Pounds: ", weight * (20/9))

else: 
    print("Invalid input")

