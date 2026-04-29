# Multiplication table from 1 to 10 using nested loop

for i in range(1, 11):        # outer loop for numbers 1 to 10
    for j in range(1, 11):    # inner loop for multiplication
        print(i, "x", j, "=", i*j)
    print()   # blank line after each table