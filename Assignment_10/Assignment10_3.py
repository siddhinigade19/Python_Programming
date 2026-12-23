# program which accept one no and print factorial of that number

num = int(input("Enter one number: "))

fact = 1

for i in range(1, num+1):
    fact = fact * i

print("Factorial is: ",fact)