# program which accept no from user and check whether it is divisible by 3 and 5

num = int(input("Enter the number: "))

if num % 3 == 0 and num % 5 == 0:
    print("Number is divisible by 3 and 5")

else:
    print("Number is not divisible by 3 and 5")