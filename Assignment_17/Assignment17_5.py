# program which accept one no for user and check whether no is prime or not
# Input : 5                 Output: It is Prime no

num = int(input("Enter a number: "))

flag = 0

if num > 1:

    for i in range(2, num):

        if num % i == 0:
            flag = 1
            break

    if flag == 0:
        print("It is Prime Number")

    else:
        print("It is Not a Prime Number")
