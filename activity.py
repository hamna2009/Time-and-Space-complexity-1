# This code calculates the sum of the first n natural numbers. The no. of iterations is 1 for any no.
def add1(n):
    return n*(n+1)/2
print(add1(10))  

# This code calculates the sum of the first n natural numbers using a for loop. No.of iterations is n
def add2(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total
print(add2(10))  

# This code calculates the sum of the first n natural numbers using a recursive function. The no. of iterations is n
def add3(n):
    if n == 0:
        return 0
    else:
        return n + add3(n - 1)
print(add3(10))

# This code calculates the sum of the first n natural numbers using a while loop. The no. of iterations is n
def add4(n):
    total = 0
    i = 1
    while i <= n:
        total += i
        i += 1
    return total
print(add4(10))

# This code calculates the sum of the first n natural numbers using a nested loop. The no. of iterations is n*(n+1)/2. This is equal to add1(n).
# This is not efficient for large n. 
def add5(n):
    total = 0
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            total += 1
    return total
