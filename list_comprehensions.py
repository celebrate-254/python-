squares = [x**2 for x in range(5)]

#same as 

squares = []
for x in range(5):
    squares.append(x**2)


#with condition 
evens = [x for x in range(10) if x % 2 ==0 ]