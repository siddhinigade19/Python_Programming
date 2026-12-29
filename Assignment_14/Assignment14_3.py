# lambda fun which accept two nos and return maximum no

Maximum = lambda num1, num2 : num1 if num1 > num2 else num2

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

result = Maximum(num1, num2)

print("Maximum is: ",result)