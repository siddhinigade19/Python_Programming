# program which accept one number and print reverse of that number
# INPUT : 123               OUTPUT: 321

num = int(input("Enter the number: "))

rev = 0

while num > 0:
    digit = num % 10
    rev = rev * 10 + digit
    num = num // 10

print("Reverse number is: ",rev)