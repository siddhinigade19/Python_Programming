# program which accept no from user and return addition of digits in that no
# INPUT : 5187934               OUTPUT : 37

num = int(input("Enter a number : "))


sum = 0

while num != 0:
    digit = num % 10

    sum = sum + digit

    num = num // 10

print("Addition of digits: ",sum)