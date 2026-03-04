
def calc_score():
    try:

        score = float(input("Key in your score to calculate your percentage score: "))

        percentage_score = f"{(score) * 2}%"

        if ((score >= 0) and (score<=50)):
            print(percentage_score)

        else:
            print("Error!!! Key in a positive value")

    except ValueError:
        print("Innvalid input")


while True:
    calc_score()