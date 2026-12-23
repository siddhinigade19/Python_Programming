# program which accept one no and check whether it is perfect no or not
# INPUT: 6              OUTPUT: Perfect number

num = int(input("Enter one number: "))

sum = 0
i = 1

while i < num:
    if num % i == 0:
        sum = sum + i

    i = i + 1

if sum == num:
    print("Perfect Number")
else:
    print("Not a Perfect Number")