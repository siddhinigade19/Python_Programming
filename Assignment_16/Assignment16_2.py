# function named as ChkNum(). and display even no otherwise odd number

def ChkNum():

    num = int(input("Enter a number: "))

    if(num % 2 == 0):
        print("Even Number")

    else:
        print("Odd Number")

ChkNum()