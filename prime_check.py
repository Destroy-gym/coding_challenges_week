def is_prime():
    number = int(input(("What number would you like to check for prime? ")))

    if number <= 1: 
        print(False)
        print("False")
    else:
        is_prime = True
        for i in range(2, int(number**0.5) + 1):
            if number % i == 0:
                is_prime = False
                print("False") 
                break
            print(is_prime)
            print("True")
is_prime()