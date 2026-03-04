cal_to_units = 24
name_of_unit = "hours"

def days_to_units(num_of_days):
    if num_of_days >= 0:
        return f"{num_of_days} days are {num_of_days * cal_to_units} {name_of_unit}"
    elif num_of_days <0:
        return "Invalid input, negative numbers are not allowed"
    else:
        return "Invalid input"

user_input = input("Hey user, enter a number of days and i will convert it to hours!\n")


if user_input.isdigit():
    user_input_num = int(user_input)
    calculated_value = days_to_units(user_input_num)
    print(calculated_value)

else: 
    print("Make use of whole numbers only ")