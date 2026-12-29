# lambda fun which accept one no and returns True if no is even otherwise false

Even = lambda num : num % 2 == 0

num = int(input("Enter a number : "))

Result = Even(num)

print(Result)