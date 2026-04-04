
#range

for i in range(5):
    print(f"Unspecified {i}")


for i in range(1,6):
    print(f"Specified {i}")


for i in range(0, 10, 2):
    print(f"Specified iteration {i}")


#break statement
for i in range(10):
    if i == 5:
        break

    print(i,"break")


#continue = skip the current iteration
for i in range(5):
    if i == 2:
        continue

    print(i, "continue")


#Else = runs if loop did not break
for i in range(3):
    print(i, "Else")
else:
    print("Done")
