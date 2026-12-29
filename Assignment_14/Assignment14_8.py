# lambda fun which accept two nos and returns addition

Addition = lambda num1, num2 : num1 + num2

num1 = int(input("Enter first number : "))
num2 = int(input("Enter second number: "))

Result = Addition(num1, num2)

print("Addition is: ",Result)