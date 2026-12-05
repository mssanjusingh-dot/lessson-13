def factorial(x) :
    """this is a recursive function to find the factorialof an integer """
    if x == 0 or x == 1 :
        return 1 

    else :
        return x * factorial(x-1)

print(factorial.__doc__)

print("the factorial of 0",factorial(0))
print("the factorial of 17",factorial(17))
print("the factorial of 15",factorial(15))
print("the factorial of 3",factorial(3))


