# program which accept one number and display below patter
# INPUT : 5
# OUTPUT : *    *   *   *   *
#          *    *   *   *   *
#          *    *   *   *   *
#          *    *   *   *   *
#          *    *   *   *   *

Num = int(input("Enter a number: "))

for i in range(Num):

    for j in range(Num):
        print("*", end = " ")

    print()
