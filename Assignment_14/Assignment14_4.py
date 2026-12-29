# lambda function which accept two nos and return minimum no

Minimum = lambda num1, num2 : num1 if num1 < num2 else num2

num1 = int(input("Enter first number : "))
num2 = int(input("Enter second number: "))

Result = Minimum(num1, num2)

print("Minimum number is: ",Result)