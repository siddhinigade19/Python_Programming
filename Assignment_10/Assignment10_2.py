# program to accept one no and print sum of first N natural number

num = int(input("Enter the number: "))

sum = 0

for i in range(1, num+1):
    sum = sum + i

print("Sum is: ",sum)