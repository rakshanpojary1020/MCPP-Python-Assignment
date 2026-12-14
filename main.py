import mymath

while True:
    print("1-Factorial 2-Prime check 3-Reverse number 4-Exit")
    ch = int(input("Enter your choice: "))

    if ch == 4:
        break

    n = int(input("Enter a number: "))

    if ch == 1:
        print("Factorial =", mymath.factorial(n))
    elif ch == 2:
        if mymath.is_prime(n):
            print(n, "is prime")
        else:
            print(n, "is not prime")
    elif ch == 3:
        print("Reverse =", mymath.reverse_number(n))
    else:
        print("Invalid choice")
    print()
