# program which contains one function ChkGreater() that accepts two nos and print the greater number

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

def ChkGreater(a,b):
    if a > b:
        print("the first number is greater: ",a)

    else:
        print("the second number is greater: ",b)

ChkGreater(num1, num2)