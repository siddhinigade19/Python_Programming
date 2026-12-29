# lambda fun which accept one no and return cube of that no

CheckCube = lambda num : num * num * num

num = int(input("Enter the number: "))

result = CheckCube(num)

print("Cube of number is: ",result)