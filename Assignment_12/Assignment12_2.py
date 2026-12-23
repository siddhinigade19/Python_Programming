# program which accepts one number and print its factors
# INPUT : 12        OUTPUT: 1 2 3 4 6 12

num = int(input("Enter one number: "))

i = 1

while i <= num:
    if num % i == 0:
        print(i)

    i = i + 1