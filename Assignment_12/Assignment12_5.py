# program which accept one no and print that many no in reverse order
# input : 5         output: 5   4   3   2   1

num = int(input("Enter the number: "))

for i in range(num, 0, -1):
    print(i)