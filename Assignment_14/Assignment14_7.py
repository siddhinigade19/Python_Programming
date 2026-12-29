# lambda fun which accept one no and return true if divisible by 5

Divisible = lambda num : num % 5 == 0

num = int(input("Enter a number : "))

Result = Divisible(num)

print(Result)