# Lambda function which accept one no from user and return square of that no

CheckSquare = lambda num : num * num

num = int(input("Enter a number: "))

result = CheckSquare(num)

print("Square of number is: ",result)