# lambda fun which accept one no and return true if no is odd otherwise false

Odd = lambda num : num % 2 != 0

num = int(input("Enter a number: "))

Result = Odd(num)

print(Result)