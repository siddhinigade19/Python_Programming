# program which accept one number and print sum of digits
# INPUT : 123           OUTPUT : 6

num = int(input("Enter one number: "))

count = 0
sum = 0

while num > 0:
    digit = num % 10
    count = count + 1
    num = num // 10

    sum = sum + digit

print("Summation of digits: ",sum)