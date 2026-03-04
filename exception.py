try:
    age = int(input("Age: "))
    income = 20000
    risk = income / age
    print(f"You are currently {age} years old")

except ZeroDivisionError:
    print("Age can not be zero")
    
except ValueError:
    print("Invalid input")