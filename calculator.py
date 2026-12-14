def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        print("Cannot divide by zero")
    else:
        return a / b

while True:
    print("1-Add 2-Subtract 3-Multiply 4-Divide 5-Exit")
    ch = int(input("Enter your choice: "))

    if ch == 5:
        print("Bye")
        break

    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    if ch == 1:
        print("Sum =", add(a, b))
    elif ch == 2:
        print("Difference =", subtract(a, b))
    elif ch == 3:
        print("Product =", multiply(a, b))
    elif ch == 4:
        result = divide(a, b)
        if result is not None:
            print("Quotient =", result)
    else:
        print("Invalid choice")
    print()
