# program which accept no from user and return no of digits in that no
# INPUT : 5187934           OUTPUT: 7

num = int(input("Enter a number : "))

count = 0

while num != 0:
    num = num // 10
    count = count + 1

print("Number of digits: ",count)