# program which accept no from user and check whether that no is positive or negative or zero
# INPUT : 11        OUTPUT: Positive no
# INPUT : -8        OUTPUT: Negative no


num = int(input("Enter a number: "))

if(num > 1):
    print("Positive number")

elif(num < 0):
    print("Negative number")

else:
    print("Zero")