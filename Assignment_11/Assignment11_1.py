# program which accept one no and check whether it is prime or not

num = int(input("Enter one number: "))

if num > 1:
    for i in range(2, num):
        if num % i == 0:
            print("Not a Prime Number")
            break

    else:
        print("Prime Number")
else:
    print("Not a Prime Number")