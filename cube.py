def cube(number) :
    return number * number * number

def divisibiltiy_3(number) :
    if number % 3 ==0 :
        return cube (number)

    else :
        return False

print("cube  of the number given is",divisibiltiy_3(339))
print("cube  of the number given is",divisibiltiy_3(86))
