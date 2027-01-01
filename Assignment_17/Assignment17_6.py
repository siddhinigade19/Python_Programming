# program which accept one no and display below pattern
# INPUT : 5
# OUTPUT : *    *   *   *   *
#          *    *   *   *   
#          *    *   *   
#          *    *   
#          *    

num = int(input("Enter a number: "))

for i in range(num):

    for j in range(num - i):
        print("*", end = " ")

    print()