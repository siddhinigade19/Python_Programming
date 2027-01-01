# program which accept one no from user and return its factorial

num = int(input("Enter a number: "))

fact = 1

for i in range(1, num + 1):

    fact = fact * i

print("Factorial is: ",fact)