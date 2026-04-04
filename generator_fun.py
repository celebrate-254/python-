def count_up(n):
    for i in range(n):
        yield i


#Usage

for num in count_up(5):
    print(num)