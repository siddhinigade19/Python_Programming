# program to accept one number and print count of digits in that number
# Input: 7521         OUTPUT : 4

num = int(input("Enter one number: "))

count = 0

while num > 0:
    digit = num % 10
    count = count + 1
    num = num // 10

print("Number of digits: ",count)